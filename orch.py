#!/usr/bin/env python3
"""orch — 多 agent 小总控（macOS / Windows / Linux）

用 Claude Code 当主控，通过本程序调用 Gemini CLI、Codex CLI(DeepSeek) 等命令行 agent，
所有运行都记录在 .orch/ 里，并提供一个本地网页看板实时查看。

只用 Python 标准库，需要 Python 3.11+。

常用：
  python orch.py init                         # 在项目根目录初始化
  python orch.py doctor                       # 检查各个 CLI 装好没有
  python orch.py dashboard                    # 打开看板 http://127.0.0.1:8765
  python orch.py plan "需求描述" --bg          # 让 Gemini 独立出方案
  python orch.py dispatch tasks/xxx.md        # 把派活单发给 DeepSeek（后台）
  python orch.py review                       # 让 DeepSeek 审查当前分支（最多 2 轮）
  python orch.py run gemini "随便问点什么"      # 通用调用
  python orch.py status / logs <id> / wait <id> / stop <id>
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import uuid
import webbrowser
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

if sys.version_info < (3, 11):
    sys.exit("orch 需要 Python 3.11 以上 (｡•́︿•̀｡)  当前版本: " + sys.version.split()[0])
import tomllib  # noqa: E402

IS_WIN = os.name == "nt"
CREATE_NO_WINDOW = 0x08000000
ACTIVE = ("queued", "running")

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# ───────────────────────── 默认文件内容 ─────────────────────────

DEFAULT_AGENTS_TOML = """\
# orch 的 agent 配置。每个 [agents.<名字>] 是一个可以调用的 agent。
# cmd   : 要执行的命令（列表写法，不经过 shell）。任务内容怎么传给 agent：
#         - 默认通过 stdin 传进去
#         - cmd 里写了 {prompt_file}：换成任务文件的路径（agent 自己去读），不再用 stdin
#         - cmd 里写了 {prompt}：直接换成任务全文（任务很长时不推荐，尤其是 Windows）
# label : 看板上显示的名字      role : 一句话说明它负责什么
# env   : （可选）额外的环境变量，例如 env = { NO_COLOR = "1" }
# 改完后运行  python orch.py doctor  检查。

[settings]
dashboard_port = 8765
max_review_rounds = 2      # 每个分支最多自动审查几轮
default_dispatch_to = "deepseek"
default_plan_agent = "gemini"
default_review_agent = "deepseek-review"
commander = "claude"

[agents.claude]
label = "Claude"
role = "主控（也可以被单独调用）"
color = "#E07A55"
cmd = ["claude", "-p"]

[agents.gemini]
label = "Gemini (Antigravity)"
role = "独立出方案 / 审交互和文案"
color = "#6E9BFF"
# Gemini CLI 已不支持用 Google 账号登录，改用 Antigravity CLI (agy) 的 headless 模式。
# agy 从参数读任务，所以用 {prompt_file}：orch 会换成任务文件路径，让它自己去读。
cmd = ["agy", "-p", "Read the file {prompt_file} and carry out the task described in it."]

[agents.deepseek]
label = "DeepSeek"
role = "写成块的后端"
color = "#3FC8B4"
# 通过 Codex CLI 调用 DeepSeek（先按 README 用 DeepSeek 官方脚本配置 Codex）。
# "-" 表示从 stdin 读任务；--full-auto 允许它在项目目录内改文件、跑命令。
cmd = ["codex", "exec", "--full-auto", "-m", "deepseek-v4-pro", "-"]
# 如果改用 DeepSeek Harness (dsh)，换成下面这行（{prompt_file} 会被换成任务文件路径）：
# cmd = ["dsh", "--profile", "headless", "Read the file {prompt_file} and carry out the task described in it."]

[agents.deepseek-review]
label = "DeepSeek Flash"
role = "审查 PR（只读）"
color = "#2FA89A"
# 不加 --full-auto 时 codex exec 默认是只读沙箱，正适合审查
cmd = ["codex", "exec", "-m", "deepseek-flash", "-"]
"""

TASK_TEMPLATE = """\
# 派活单：<标题>

## 背景
（为什么要做，1~3 句话）

## 要做什么
-

## 接口（必须严格遵守）
```
函数签名 / API 路径 / 请求和返回的数据结构
```

## 不要做
- 不要改前端代码（前端由主控负责）
-

## 验收标准
- [ ] 测试命令：`pytest tests/test_xxx.py`，全部通过
- [ ]

## 相关文件
-
"""

CLAUDE_SECTION = """\
<!-- orch:start -->
## 多 agent 工作流（用 orch 调度）

分工：
- **Claude（总指挥）**：搭大框架，负责审美和设计，定接口和验收标准，最后验收。
- **Gemini（副指挥）**：提供设计灵感、润色文案，独立出一份并列方案；参与验收。
- **DeepSeek（执行）**：干成块的活，**前端也归它**。
- **用户（裁定）**：在 Claude 和 Gemini 的两份方案里拍板。

其他 agent 都通过 `python orch.py ...` 调用（在项目根目录执行）。
用户会在网页看板（`python orch.py dashboard`）上实时看每个 agent 在做什么。

### 流程
1. 用户说出需求 → Claude 读代码，写大框架方案（架构 + 视觉/交互设计）到 `plans/<日期>-claude.md`。
2. 同时运行 `python orch.py plan "<需求的完整描述>" --bg`，让 Gemini 独立出并列方案（侧重设计灵感和文案），
   再用 `python orch.py wait <id>` 等结果（输出在 `plans/` 里）。
3. 把两份整理成 `plans/<日期>-options.md`：方案 A（Claude）和方案 B（Gemini）并排对比，
   列出关键差异和各自的取舍，可以附 Claude 的推荐。然后**停下来，等用户裁定**（不要自己合并）。
4. 裁定后，Claude 写定设计规范、接口和验收标准（能自动化的先写成会失败的测试），
   照 `tasks/_TEMPLATE.md` 写派活单 `tasks/<名字>.md`。
5. `python orch.py dispatch tasks/<名字>.md --bg`（默认派给 DeepSeek，前端和后端都给它），再 `python orch.py wait <id>`。
6. 验收（两人一起）：
   - Claude：读 `receipts/<名字>.json` 和 `git diff`，跑测试，截图看视觉效果。
   - Gemini：`python orch.py run gemini -f <验收说明> --out reviews/<日期>-<名字>-gemini.md --title "验收：交互和文案"`。
   - 有问题就补充派活单，重新 dispatch 给 DeepSeek。
7. 通过后开 PR，运行 `python orch.py review` 做代码审查（每个分支最多 2 轮），处理意见后合并。

### 规则
- 长任务一律加 `--bg`，然后用 `wait`（单次最多等 9 分钟，没结束就再 wait 一次）。
- DeepSeek 不可用（`orch doctor` 报 ✗）时，先告诉用户，经同意才改派给别人。
- 不要把 API key、密码写进派活单、方案或 prompt。
- `python orch.py status` 看所有任务；`python orch.py logs <id>` 看某个 agent 的完整输出。
<!-- orch:end -->
"""

PLAN_PROMPT = """\
你是这个项目的「副指挥」：负责设计灵感和文案润色。主控 Claude 也会独立出一份方案，两份会并排交给用户裁定。
请大胆给出和常规做法不同的设计思路（视觉、交互、文案），并把文案写成可以直接用的成品。
请阅读当前目录下的代码（只读，不要修改任何文件），针对下面的需求给出你的方案。

## 需求
<<REQ>>

## 输出要求（Markdown，直接输出方案正文）
1. 需求理解：你认为的目标和边界
2. 方案要点：分条编号，每条都能被单独采纳或拒绝
3. 涉及的文件 / 接口变更
4. 风险和不确定的地方
5. 建议的验收标准（尽量能写成自动化测试）
"""

DISPATCH_SUFFIX = """\

---
## 交付规则（由 orch 自动附加）
- 只改完成这张派活单所需的文件，不要顺手重构无关代码。
- 完成后运行派活单里写的测试命令。
- 最后把回执写到 `<<RECEIPT>>`（JSON，UTF-8 编码），格式如下：
```json
{"task": "<<TASK>>", "status": "done | partial | blocked", "files_changed": ["..."],
 "tests": {"command": "...", "passed": true, "summary": "..."},
 "notes": "需要主控注意的事、没做完的部分"}
```
- 就算没做完也要写回执，并在 status 和 notes 里说明原因。
"""

REVIEW_PROMPT = """\
你是代码审查者（第 <<ROUND>>/<<MAX>> 轮）。请审查下面的 git diff（基准：<<BASE>>，分支：<<BRANCH>>）。
重点看：正确性 bug、安全问题、与接口/验收标准不符、缺少的测试。不要纠结代码风格。

输出 Markdown：
- 第一行必须是 `VERDICT: APPROVE` 或 `VERDICT: REQUEST_CHANGES`
- 然后逐条列出问题：文件:行号、问题、建议改法、严重程度（高/中/低）

```diff
<<DIFF>>
```
"""


# ───────────────────────── 基础工具 ─────────────────────────

def die(msg: str, code: int = 1):
    print(f"✗ {msg}", file=sys.stderr)
    sys.exit(code)


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def parse_iso(s: str | None):
    try:
        return dt.datetime.fromisoformat(s) if s else None
    except ValueError:
        return None


def fmt_dur(rec: dict) -> str:
    a = parse_iso(rec.get("started"))
    if not a:
        return "-"
    b = parse_iso(rec.get("ended")) or dt.datetime.now().astimezone()
    s = int((b - a).total_seconds())
    return f"{s // 60}m{s % 60:02d}s" if s >= 60 else f"{s}s"


def pid_alive(pid: int | None) -> bool:
    if not pid:
        return False
    if IS_WIN:
        import ctypes
        k32 = ctypes.windll.kernel32
        h = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = k32.GetExitCodeProcess(h, ctypes.byref(code))
        k32.CloseHandle(h)
        return bool(ok) and code.value == 259  # STILL_ACTIVE
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def kill_tree(pid: int | None):
    if not pid:
        return
    if IS_WIN:
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"],
                       capture_output=True, creationflags=CREATE_NO_WINDOW)
        return
    try:
        os.killpg(int(pid), signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        return
    for _ in range(30):
        if not pid_alive(pid):
            return
        time.sleep(0.1)
    try:
        os.killpg(int(pid), signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def git(root: Path, *args: str) -> str:
    try:
        r = subprocess.run(["git", *args], cwd=root, capture_output=True)
    except FileNotFoundError:
        die("找不到 git，请先安装 git")
    if r.returncode != 0:
        die("git " + " ".join(args) + " 失败：" + r.stderr.decode("utf-8", "replace").strip())
    return r.stdout.decode("utf-8", "replace")


# ───────────────────────── 项目上下文 ─────────────────────────

class Ctx:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.orch = self.root / ".orch"
        self.runs = self.orch / "runs"
        self.logs = self.root / "logs"
        self.plans = self.root / "plans"
        self.tasks = self.root / "tasks"
        self.receipts = self.root / "receipts"
        self.reviews = self.root / "reviews"
        self._cfg = None

    @staticmethod
    def find(start: str | None = None) -> "Ctx":
        p = Path(start or Path.cwd()).resolve()
        for d in [p, *p.parents]:
            if (d / "agents.toml").exists():
                return Ctx(d)
        return Ctx(p)

    @property
    def cfg(self) -> dict:
        if self._cfg is None:
            p = self.root / "agents.toml"
            if not p.exists():
                die("找不到 agents.toml，先在项目根目录运行  python orch.py init")
            try:
                with p.open("rb") as f:
                    self._cfg = tomllib.load(f)
            except tomllib.TOMLDecodeError as e:
                die(f"agents.toml 格式有误：{e}")
        return self._cfg

    def setting(self, key: str, default=None):
        return self.cfg.get("settings", {}).get(key, default)

    def agents(self) -> dict:
        return self.cfg.get("agents", {})

    def agent(self, name: str) -> dict:
        a = self.agents().get(name)
        if not a:
            die(f"agents.toml 里没有 agent「{name}」。现有：{', '.join(self.agents()) or '无'}")
        if not a.get("cmd"):
            die(f"agent「{name}」没有设置 cmd")
        return a

    def rel(self, p: Path) -> str:
        try:
            return p.resolve().relative_to(self.root).as_posix()
        except ValueError:
            return str(p)

    # ---- run 记录 ----
    def run_path(self, rid: str) -> Path:
        return self.runs / f"{rid}.json"

    def save_run(self, rec: dict):
        self.runs.mkdir(parents=True, exist_ok=True)
        p = self.run_path(rec["id"])
        tmp = p.with_name(p.name + f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        for _ in range(40):
            try:
                os.replace(tmp, p)
                return
            except PermissionError:  # Windows：别的进程正在读
                time.sleep(0.05)
        os.replace(tmp, p)

    def load_run(self, rid: str) -> dict:
        p = self.run_path(rid)
        err = None
        for _ in range(10):
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, PermissionError) as e:
                err = e
                time.sleep(0.05)
        raise RuntimeError(f"读取 {p} 失败：{err}")

    def resolve_id(self, prefix: str) -> str:
        if self.run_path(prefix).exists():
            return prefix
        hits = sorted(p.stem for p in self.runs.glob("*.json") if p.stem.startswith(prefix)) \
            if self.runs.exists() else []
        if not hits:
            die(f"找不到任务 {prefix}（用 python orch.py status 看列表）")
        if len(hits) > 1:
            die(f"{prefix} 对应多个任务：{', '.join(hits[:8])}，请写长一点")
        return hits[0]

    def reconcile(self, rec: dict) -> dict:
        """worker 进程已经不在了但状态还是 running/queued → 标记为 lost。"""
        if rec.get("status") not in ACTIVE:
            return rec
        if rec["status"] == "queued":
            created = parse_iso(rec.get("created"))
            young = created and (dt.datetime.now().astimezone() - created).total_seconds() < 60
            if young or pid_alive(rec.get("worker_pid")):
                return rec
        elif pid_alive(rec.get("worker_pid")):
            return rec
        try:
            latest = self.load_run(rec["id"])
        except Exception:
            return rec
        if latest.get("status") not in ACTIVE:
            return latest
        kill_tree(latest.get("pid"))  # 别留下没人管的子进程
        latest.update(status="lost", ended=latest.get("ended") or now_iso(),
                      error="worker 进程意外退出（电脑休眠/被关掉了？）")
        self.save_run(latest)
        return latest

    def list_runs(self, limit: int | None = None) -> list[dict]:
        if not self.runs.exists():
            return []
        recs = []
        for p in self.runs.glob("*.json"):
            try:
                recs.append(self.reconcile(json.loads(p.read_text(encoding="utf-8"))))
            except Exception:
                continue
        recs.sort(key=lambda r: r.get("created", ""), reverse=True)
        return recs[:limit] if limit else recs


# ───────────────────────── 运行 agent ─────────────────────────

def new_id() -> str:
    return dt.datetime.now().strftime("%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:3]


def create_run(ctx: Ctx, agent: str, kind: str, title: str, prompt: str, *,
               out: Path | None = None, **extra) -> dict:
    ctx.agent(agent)  # 校验
    rid = new_id()
    ctx.runs.mkdir(parents=True, exist_ok=True)
    (ctx.runs / f"{rid}.prompt.md").write_text(prompt, encoding="utf-8")
    rec = {
        "id": rid, "agent": agent, "kind": kind, "title": title[:120],
        "status": "queued", "created": now_iso(), "started": None, "ended": None,
        "exit_code": None, "pid": None, "worker_pid": None,
        "log": f"logs/{rid}-{agent}.log",
        "out": ctx.rel(out) if out else None,
        "prompt_file": f".orch/runs/{rid}.prompt.md",
    }
    rec.update({k: v for k, v in extra.items() if v is not None})
    ctx.save_run(rec)
    return rec


def execute(ctx: Ctx, rid: str, echo: bool) -> int:
    rec = ctx.load_run(rid)
    agent = ctx.agent(rec["agent"])
    cmd = [str(c) for c in agent["cmd"]]
    log_path = ctx.root / rec["log"]
    log_path.parent.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()
    logf = open(log_path, "ab")

    def logw(b: bytes):
        with lock:
            logf.write(b)
            logf.flush()
            if echo:
                try:
                    sys.stdout.buffer.write(b)
                    sys.stdout.flush()
                except Exception:
                    pass

    def finish(status: str, code, **kw):
        latest = ctx.load_run(rid)
        latest.update(status=status, exit_code=code, ended=now_iso(), **kw)
        if not latest.get("started"):
            latest["started"] = latest["ended"]
        ctx.save_run(latest)
        logw(f"\n■ {status}  exit={code}  {latest['ended']}\n".encode())
        logf.close()
        return latest

    prompt_rel = rec.get("prompt_file") or f".orch/runs/{rid}.prompt.md"
    prompt_text = (ctx.root / prompt_rel).read_text(encoding="utf-8")
    use_stdin = True
    for i, c in enumerate(cmd):
        if "{prompt_file}" in c or "{prompt}" in c:
            use_stdin = False
            cmd[i] = c.replace("{prompt_file}", prompt_rel).replace("{prompt}", prompt_text)

    exe = shutil.which(cmd[0])
    if not exe:
        finish("failed", 127, error=f"找不到命令 {cmd[0]}，请先安装，或修改 agents.toml",
               worker_pid=os.getpid())
        return 127
    cmd[0] = exe

    env = os.environ.copy()
    env.update({k: str(v) for k, v in agent.get("env", {}).items()})
    env["ORCH_RUN_ID"] = rid
    env.setdefault("PYTHONIOENCODING", "utf-8")
    kw: dict = dict(cwd=ctx.root, stdin=subprocess.PIPE if use_stdin else subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE, env=env)
    if IS_WIN:
        kw["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kw["start_new_session"] = True

    try:
        proc = subprocess.Popen(cmd, **kw)
    except OSError as e:
        finish("failed", None, error=f"启动失败：{e}", worker_pid=os.getpid())
        return 1

    rec = ctx.load_run(rid)
    rec.update(status="running", pid=proc.pid, worker_pid=os.getpid(), started=now_iso(),
               cmd=" ".join(str(c) for c in agent["cmd"]))
    ctx.save_run(rec)
    logw(f"▶ [{rec['agent']}] {rec['title']}\n  cmd: {rec['cmd']}\n  {rec['started']}\n\n".encode())

    prompt = prompt_text.encode("utf-8")
    out_f = None
    if rec.get("out"):
        op = ctx.root / rec["out"]
        op.parent.mkdir(parents=True, exist_ok=True)
        out_f = open(op, "wb")

    def feed():
        try:
            proc.stdin.write(prompt)
            proc.stdin.close()
        except (BrokenPipeError, OSError, ValueError):
            pass

    def pump(stream, to_out: bool):
        for line in iter(stream.readline, b""):
            logw(line)
            if to_out and out_f:
                out_f.write(line)
                out_f.flush()
        stream.close()

    threads = [threading.Thread(target=feed if use_stdin else (lambda: None), daemon=True),
               threading.Thread(target=pump, args=(proc.stdout, True), daemon=True),
               threading.Thread(target=pump, args=(proc.stderr, False), daemon=True)]
    for t in threads:
        t.start()

    interrupted = False
    try:
        code = proc.wait()
    except KeyboardInterrupt:
        interrupted = True
        kill_tree(proc.pid)
        code = proc.wait()
    for t in threads[1:]:
        t.join(timeout=5)
    if out_f:
        out_f.close()

    flag = ctx.runs / f"{rid}.stop"
    if interrupted or flag.exists():
        status = "stopped"
    else:
        status = "done" if code == 0 else "failed"

    extra = {}
    if rec.get("receipt") and status == "done":
        rp = ctx.root / rec["receipt"]
        if not rp.exists():
            extra["warning"] = "agent 正常结束，但没有写回执"
        else:
            try:
                r = json.loads(rp.read_text(encoding="utf-8"))
                extra["receipt_status"] = r.get("status")
            except Exception:
                extra["warning"] = "回执不是合法的 JSON"
    if rec.get("kind") == "review" and rec.get("out") and status == "done":
        try:
            txt = (ctx.root / rec["out"]).read_text(encoding="utf-8", errors="replace")
            m = re.search(r"VERDICT:\s*(APPROVE|REQUEST_CHANGES)", txt)
            extra["verdict"] = m.group(1) if m else "UNKNOWN"
        except OSError:
            pass
    finish(status, code, **extra)
    return code if status == "done" else (code or 1)


def spawn_bg(ctx: Ctx, rid: str):
    args = [sys.executable, str(Path(__file__).resolve()), "--root", str(ctx.root), "_worker", rid]
    ctx.orch.mkdir(parents=True, exist_ok=True)
    errlog = open(ctx.orch / "worker-errors.log", "ab")
    kw: dict = dict(cwd=ctx.root, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=errlog)
    if IS_WIN:
        kw["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW
    else:
        kw["start_new_session"] = True
    subprocess.Popen(args, **kw)
    errlog.close()


def launch(ctx: Ctx, rec: dict, bg: bool) -> int:
    if bg:
        spawn_bg(ctx, rec["id"])
        print(f"✓ 已在后台启动  id={rec['id']}  agent={rec['agent']}")
        print(f"  查看：python orch.py logs {rec['id']} -f    等待：python orch.py wait {rec['id']}")
        return 0
    print(f"▶ id={rec['id']}  agent={rec['agent']}（Ctrl+C 中止）\n")
    code = execute(ctx, rec["id"], echo=True)
    print_result(ctx, ctx.load_run(rec["id"]))
    return code


def print_result(ctx: Ctx, rec: dict):
    icon = {"done": "✓", "failed": "✗", "stopped": "■", "lost": "?"}.get(rec["status"], "…")
    print(f"\n{icon} {rec['id']}  [{rec['agent']}]  {rec['status']}  用时 {fmt_dur(rec)}")
    for key, label in (("out", "输出"), ("receipt", "回执"), ("log", "日志")):
        if rec.get(key):
            print(f"  {label}：{rec[key]}")
    for key, label in (("receipt_status", "回执状态"), ("verdict", "审查结论"),
                       ("warning", "注意"), ("error", "错误")):
        if rec.get(key):
            print(f"  {label}：{rec[key]}")


# ───────────────────────── 命令实现 ─────────────────────────

def cmd_init(ctx: Ctx, a):
    root = ctx.root
    for d in (ctx.orch, ctx.runs, ctx.logs, ctx.plans, ctx.tasks, ctx.receipts, ctx.reviews):
        d.mkdir(parents=True, exist_ok=True)
    made = []
    if not (root / "agents.toml").exists():
        (root / "agents.toml").write_text(DEFAULT_AGENTS_TOML, encoding="utf-8")
        made.append("agents.toml")
    tpl = ctx.tasks / "_TEMPLATE.md"
    if not tpl.exists():
        tpl.write_text(TASK_TEMPLATE, encoding="utf-8")
        made.append("tasks/_TEMPLATE.md")
    cm = root / "CLAUDE.md"
    existing = cm.read_text(encoding="utf-8") if cm.exists() else ""
    if "<!-- orch:start -->" not in existing:
        sep = "\n\n" if existing and not existing.endswith("\n\n") else ""
        cm.write_text(existing + sep + CLAUDE_SECTION, encoding="utf-8")
        made.append("CLAUDE.md（追加了工作流说明）")
    gi = root / ".gitignore"
    gtxt = gi.read_text(encoding="utf-8") if gi.exists() else ""
    need = [x for x in (".orch/", "logs/") if x not in gtxt.splitlines()]
    if need:
        gi.write_text(gtxt + ("" if not gtxt or gtxt.endswith("\n") else "\n")
                      + "# orch\n" + "\n".join(need) + "\n", encoding="utf-8")
        made.append(".gitignore")
    print(f"✓ 初始化完成：{root}")
    for m in made:
        print(f"  + {m}")
    print("下一步：python orch.py doctor")


def cmd_doctor(ctx: Ctx, a):
    ok = True
    print(f"Python  {sys.version.split()[0]}  ✓")
    print(f"项目    {ctx.root}")
    print(f"git     {'✓ ' + shutil.which('git') if shutil.which('git') else '✗ 没找到'}")
    if not shutil.which("git"):
        ok = False
    print("\nagents:")
    for name, ag in ctx.agents().items():
        cmd = ag.get("cmd") or []
        exe = shutil.which(str(cmd[0])) if cmd else None
        mark = "✓" if exe else "✗"
        ok &= bool(exe)
        print(f"  {mark} {name:<16} {ag.get('role', '')}")
        print(f"      {' '.join(map(str, cmd))}")
        if not exe:
            print(f"      → 没找到「{cmd[0] if cmd else '?'}」，请安装或检查 PATH")
    print("\n" + ("全部就绪 (๑•̀ㅂ•́)و✧" if ok else "有东西没装好，按上面的提示处理 (；´Д｀)"))


def read_prompt(a) -> str:
    parts = []
    if getattr(a, "file", None):
        p = Path(a.file)
        if not p.exists():
            die(f"找不到文件 {a.file}")
        parts.append(p.read_text(encoding="utf-8"))
    if getattr(a, "prompt", None):
        parts.append(" ".join(a.prompt))
    if not parts and not sys.stdin.isatty():
        parts.append(sys.stdin.read())
    text = "\n\n".join(x for x in parts if x.strip())
    if not text.strip():
        die("没有任务内容：写在命令后面，或用 -f 指定文件")
    return text


def cmd_run(ctx: Ctx, a):
    prompt = read_prompt(a)
    title = a.title or prompt.strip().splitlines()[0][:60]
    out = Path(a.out) if a.out else None
    rec = create_run(ctx, a.agent, "run", title, prompt, out=(ctx.root / out) if out else None)
    sys.exit(launch(ctx, rec, a.bg))


def cmd_plan(ctx: Ctx, a):
    req = read_prompt(a)
    agent = a.agent or ctx.setting("default_plan_agent", "gemini")
    out = ctx.plans / f"{dt.date.today():%Y%m%d}-{dt.datetime.now():%H%M}-{agent}.md"
    rec = create_run(ctx, agent, "plan", "独立方案：" + req.strip().splitlines()[0][:50],
                     PLAN_PROMPT.replace("<<REQ>>", req), out=out)
    sys.exit(launch(ctx, rec, a.bg))


def cmd_dispatch(ctx: Ctx, a):
    tp = Path(a.task)
    if not tp.exists():
        die(f"找不到派活单 {a.task}")
    agent = a.to or ctx.setting("default_dispatch_to", "deepseek")
    body = tp.read_text(encoding="utf-8")
    receipt = ctx.receipts / f"{tp.stem}.json"
    if receipt.exists():
        old = receipt.with_name(f"{tp.stem}.{dt.datetime.now():%m%d-%H%M%S}.old.json")
        receipt.rename(old)
    task_rel = ctx.rel(tp)
    prompt = body + DISPATCH_SUFFIX.replace("<<RECEIPT>>", ctx.rel(receipt)).replace("<<TASK>>", task_rel)
    m = re.search(r"^#\s*(?:派活单[:：]\s*)?(.+)$", body, re.M)
    title = (m.group(1).strip() if m else tp.stem)[:60]
    rec = create_run(ctx, agent, "dispatch", title, prompt, task=task_rel, receipt=ctx.rel(receipt))
    sys.exit(launch(ctx, rec, not a.fg))


def cmd_review(ctx: Ctx, a):
    agent = a.agent or ctx.setting("default_review_agent", "deepseek-review")
    branch = git(ctx.root, "rev-parse", "--abbrev-ref", "HEAD").strip()
    base = a.base
    diff = git(ctx.root, "diff", f"{base}...HEAD") if not a.working else git(ctx.root, "diff", "HEAD")
    if not diff.strip():
        die(f"和 {base} 相比没有改动，不需要审查")
    max_r = int(ctx.setting("max_review_rounds", 2))
    done_rounds = [r for r in ctx.list_runs()
                   if r.get("kind") == "review" and r.get("branch") == branch and r["status"] == "done"]
    rnd = len(done_rounds) + 1
    if rnd > max_r and not a.force:
        die(f"分支 {branch} 已经审查了 {len(done_rounds)} 轮（上限 {max_r}）。"
            "请人工决定；确实要再审就加 --force", code=2)
    out = ctx.reviews / f"{dt.datetime.now():%Y%m%d-%H%M}-{re.sub(r'[^\w.-]', '_', branch)}-r{rnd}.md"
    prompt = (REVIEW_PROMPT.replace("<<ROUND>>", str(rnd)).replace("<<MAX>>", str(max_r))
              .replace("<<BASE>>", base).replace("<<BRANCH>>", branch).replace("<<DIFF>>", diff))
    rec = create_run(ctx, agent, "review", f"审查 {branch} 第{rnd}轮", prompt, out=out,
                     branch=branch, round=rnd)
    sys.exit(launch(ctx, rec, a.bg))


def cmd_status(ctx: Ctx, a):
    recs = ctx.list_runs(None if a.all else 15)
    if not recs:
        print("还没有任何任务。试试：python orch.py run gemini \"你好\"")
        return
    icon = {"queued": "…", "running": "▶", "done": "✓", "failed": "✗", "stopped": "■", "lost": "?"}
    print(f"{'ID':<18} {'AGENT':<16} {'类型':<8} {'状态':<10} {'用时':>7}  标题")
    for r in recs:
        st = f"{icon.get(r['status'], ' ')} {r['status']}"
        extra = ""
        if r.get("verdict"):
            extra = f"  [{r['verdict']}]"
        elif r.get("warning"):
            extra = "  ⚠"
        print(f"{r['id']:<18} {r['agent']:<16} {r.get('kind', ''):<8} {st:<10} {fmt_dur(r):>7}  "
              f"{r.get('title', '')}{extra}")


def cmd_logs(ctx: Ctx, a):
    rid = ctx.resolve_id(a.id)
    rec = ctx.load_run(rid)
    lp = ctx.root / rec["log"]
    for _ in range(50):
        if lp.exists():
            break
        time.sleep(0.1)
    if not lp.exists():
        die("还没有日志（任务可能还在排队）")
    with open(lp, "rb") as f:
        while True:
            chunk = f.read()
            if chunk:
                sys.stdout.buffer.write(chunk)
                sys.stdout.flush()
            if not a.follow:
                break
            if ctx.reconcile(ctx.load_run(rid))["status"] not in ACTIVE:
                rest = f.read()
                if rest:
                    sys.stdout.buffer.write(rest)
                break
            time.sleep(0.5)


def cmd_wait(ctx: Ctx, a):
    ids = [ctx.resolve_id(x) for x in a.ids]
    deadline = time.time() + a.timeout
    pending = set(ids)
    while pending and time.time() < deadline:
        for rid in list(pending):
            if ctx.reconcile(ctx.load_run(rid))["status"] not in ACTIVE:
                pending.discard(rid)
        if pending:
            time.sleep(1)
    worst = 0
    for rid in ids:
        rec = ctx.load_run(rid)
        if rid in pending:
            print(f"… {rid} 仍在运行（已用 {fmt_dur(rec)}），稍后再 wait")
            worst = max(worst, 3)
        else:
            print_result(ctx, rec)
            if rec["status"] != "done":
                worst = max(worst, 1)
    sys.exit(worst)


def cmd_stop(ctx: Ctx, a):
    rid = ctx.resolve_id(a.id)
    msg = stop_run(ctx, rid)
    print(msg)


def stop_run(ctx: Ctx, rid: str) -> str:
    rec = ctx.reconcile(ctx.load_run(rid))
    if rec["status"] not in ACTIVE:
        return f"{rid} 已经是 {rec['status']}，不用停"
    (ctx.runs / f"{rid}.stop").write_text(now_iso(), encoding="utf-8")
    if rec.get("pid"):
        kill_tree(rec["pid"])
    else:
        kill_tree(rec.get("worker_pid"))
    for _ in range(30):
        if ctx.load_run(rid)["status"] not in ACTIVE:
            break
        time.sleep(0.1)
    rec = ctx.load_run(rid)
    if rec["status"] in ACTIVE:
        rec.update(status="stopped", ended=now_iso())
        ctx.save_run(rec)
    return f"■ 已停止 {rid}"


def cmd_worker(ctx: Ctx, a):
    try:
        execute(ctx, a.id, echo=False)
    except Exception as e:  # 记录下来，避免卡在 running
        try:
            rec = ctx.load_run(a.id)
            rec.update(status="failed", ended=now_iso(), error=f"worker 异常：{e!r}")
            ctx.save_run(rec)
        finally:
            raise


# ───────────────────────── 看板 ─────────────────────────

RECENT_SECONDS = 8
FALLBACK_COLORS = ["#E07A55", "#6E9BFF", "#3FC8B4", "#C792EA", "#F2C46D", "#F07F9C"]

WF_LABELS = {"plan": "并列方案", "dispatch": "派活执行", "review": "代码审查",
             "accept": "交互验收", "call": "通用调用"}


def agent_color(key: str, cfg: dict | None = None) -> str:
    """agents.toml 里配了 color 就用它，否则按 key 稳定地取一个备用色。"""
    c = str((cfg or {}).get("color") or "").strip()
    if re.fullmatch(r"#[0-9A-Fa-f]{6}", c):
        return c
    return FALLBACK_COLORS[zlib.crc32(key.encode("utf-8")) % len(FALLBACK_COLORS)]


def classify_run(rec: dict) -> str:
    """把一条任务归到看板流转图的去程边 id。"""
    kind = rec.get("kind")
    if kind == "plan":
        return "plan"
    if kind == "dispatch":
        return "dispatch"
    if kind == "review":
        return "review"
    if kind == "run":
        title = str(rec.get("title") or "")
        if str(rec.get("out") or "").startswith("reviews/") \
                or "验收" in title or "accept" in title.lower():
            return "accept"
    return "call"


def _wf_dt(value, now: dt.datetime):
    d = parse_iso(value)
    if d is None:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=now.tzinfo)
    return d


def compute_workflow(agents: dict, runs: list[dict], settings: dict,
                     now: dt.datetime) -> dict:
    """看板流转图的纯函数：节点、去程/回程边、阶段。见 plans/2026-11-24-final.md §1.1。"""
    settings = settings or {}
    commander = settings.get("commander", "claude")
    roles = {
        "plan": settings.get("default_plan_agent", "gemini"),
        "dispatch": settings.get("default_dispatch_to", "deepseek"),
        "review": settings.get("default_review_agent", "deepseek-review"),
    }
    active = [r for r in runs if r.get("status") in ACTIVE]
    counts = {"plan": 0, "dispatch": 0, "review": 0, "accept": 0, "call": 0}
    for r in runs:
        counts[classify_run(r)] += 1

    def edge_base(rec: dict, eid: str, to: str, label: str) -> dict:
        return {"id": eid, "from": rec.get("agent", ""), "to": to, "label": label,
                "run_id": rec.get("id", ""), "title": rec.get("title", ""),
                "status": rec.get("status", "")}

    active_edges = []
    for r in active:
        eid = classify_run(r)
        e = edge_base(r, eid, r.get("agent", ""), WF_LABELS[eid])
        e["from"] = commander
        e["started"] = r.get("started")
        active_edges.append(e)

    recent_edges = []
    for r in runs:
        st = r.get("status")
        if st not in ("done", "failed"):
            continue
        ended = _wf_dt(r.get("ended"), now)
        if ended is None or (now - ended).total_seconds() > RECENT_SECONDS:
            continue
        eid = classify_run(r)
        if st == "failed":
            back, to, label = "failed", commander, "失败"
        elif eid == "plan":
            back, to, label = "proposal", "user", "呈交裁定"
        elif eid == "dispatch":
            back, to, label = "receipt", commander, "交付回执"
        elif eid == "review":
            verdict = r.get("verdict")
            if verdict == "APPROVE":
                back, to, label = "approved", "user", "审查通过"
            elif verdict == "REQUEST_CHANGES":
                back, to, label = "rework", roles["dispatch"], "返工"
            else:
                continue
        elif eid == "accept":
            back, to, label = "accepted", commander, "验收结论"
        else:
            back, to, label = "result", commander, "返回结果"
        e = edge_base(r, back, to, label)
        e["ended"] = r.get("ended")
        recent_edges.append(e)

    stage, stage_run = "idle", None
    epoch = dt.datetime.min.replace(tzinfo=now.tzinfo)

    def stamp(rec: dict, key: str):
        return _wf_dt(rec.get(key), now) or epoch

    if active:
        newest = max(active, key=lambda r: stamp(r, "created"))
        stage = {"plan": "planning", "dispatch": "dispatching", "accept": "accepting",
                 "review": "reviewing", "call": "working"}[classify_run(newest)]
        stage_run = newest.get("id")
    else:
        finished = [r for r in runs
                    if r.get("status") not in ACTIVE and _wf_dt(r.get("ended"), now)]
        if finished:
            newest = max(finished, key=lambda r: stamp(r, "ended"))
            st, eid = newest.get("status"), classify_run(newest)
            if eid == "plan" and st == "done":
                stage = "waiting_decision"
            elif eid == "review" and newest.get("verdict") == "APPROVE":
                stage = "approved"
            elif eid == "review" and newest.get("verdict") == "REQUEST_CHANGES":
                stage = "changes_requested"
            elif st in ("failed", "lost"):
                stage = "error"
            if stage != "idle":
                stage_run = newest.get("id")

    nodes = [{"key": "user", "label": "你", "role": "需求 · 拍板", "busy": False,
              "color": "#E8E6E1"}]
    seen = set()
    if commander not in agents and commander != "user":
        nodes.append({"key": commander, "label": commander, "role": "主控",
                      "busy": bool(active), "color": agent_color(commander)})
        seen.add(commander)
    for k, v in agents.items():
        seen.add(k)
        nodes.append({"key": k, "label": v.get("label", k), "role": v.get("role", ""),
                      "busy": any(r.get("agent") == k for r in active),
                      "color": agent_color(k, v)})
    for r in runs:
        a = str(r.get("agent") or "")
        if a and a not in seen and a != "user":
            seen.add(a)
            nodes.append({"key": a, "label": a,
                          "role": "历史席位（已不在 agents.toml 中）",
                          "busy": any(x.get("agent") == a for x in active),
                          "color": agent_color(a)})
    for n in nodes:
        if n["key"] == commander:
            n["busy"] = bool(active)

    return {
        "commander": commander,
        "roles": roles,
        "nodes": nodes,
        "active_edges": active_edges,
        "recent_edges": recent_edges,
        "counts": counts,
        "stage": stage,
        "stage_run": stage_run,
        "active_count": len(active),
    }


VIEWABLE_DIRS = ("plans", "tasks", "receipts", "reviews", "logs")


def make_handler(ctx: Ctx):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj, code=200):
            self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")

        def do_GET(self):
            u = urlparse(self.path)
            q = parse_qs(u.query)
            if u.path == "/":
                return self._send(200, DASHBOARD_HTML.encode("utf-8"), "text/html; charset=utf-8")
            if u.path == "/api/runs":
                agents = [{"key": k, "label": v.get("label", k), "role": v.get("role", ""),
                           "color": agent_color(k, v)}
                          for k, v in ctx.agents().items()]
                runs = ctx.list_runs(200)
                wf = compute_workflow(ctx.agents(), runs, ctx.cfg.get("settings", {}),
                                      dt.datetime.now().astimezone())
                return self._json({"project": ctx.root.name, "agents": agents,
                                   "runs": runs, "now": now_iso(), "workflow": wf})
            if u.path == "/api/log":
                rid = (q.get("id") or [""])[0]
                off = int((q.get("offset") or ["0"])[0] or 0)
                if not re.fullmatch(r"[\w-]+", rid) or not ctx.run_path(rid).exists():
                    return self._json({"error": "no such run"}, 404)
                lp = ctx.root / ctx.load_run(rid)["log"]
                if not lp.exists():
                    return self._json({"text": "", "offset": 0, "size": 0})
                size = lp.stat().st_size
                if off > size:
                    off = 0
                start = max(off, size - 400_000) if off == 0 else off
                with open(lp, "rb") as f:
                    f.seek(start)
                    data = f.read(1_000_000)
                return self._json({"text": data.decode("utf-8", "replace"),
                                   "offset": start + len(data), "size": size,
                                   "truncated": start > 0 and off == 0})
            if u.path == "/api/file":
                rel = (q.get("path") or [""])[0]
                p = (ctx.root / rel).resolve()
                try:
                    top = p.relative_to(ctx.root).parts[0]
                except (ValueError, IndexError):
                    return self._json({"error": "forbidden"}, 403)
                prompt_ok = bool(re.fullmatch(r"\.orch/runs/[\w-]+\.prompt\.md", rel)) \
                    and p.parent == ctx.runs.resolve()
                if top not in VIEWABLE_DIRS and not prompt_ok:
                    return self._json({"error": "forbidden"}, 403)
                if not p.is_file():
                    return self._json({"error": "还没有这个文件"}, 404)
                return self._json({"text": p.read_text(encoding="utf-8", errors="replace")[:500_000]})
            self._send(404, b"not found", "text/plain")

        def do_POST(self):
            u = urlparse(self.path)
            if self.headers.get("X-Orch") != "1":  # 防止其他网页跨站调用
                return self._json({"error": "forbidden"}, 403)
            if u.path == "/api/stop":
                rid = (parse_qs(u.query).get("id") or [""])[0]
                if not re.fullmatch(r"[\w-]+", rid) or not ctx.run_path(rid).exists():
                    return self._json({"error": "no such run"}, 404)
                return self._json({"message": stop_run(ctx, rid)})
            self._send(404, b"not found", "text/plain")

    return H


def cmd_dashboard(ctx: Ctx, a):
    ctx.cfg  # 校验配置
    port = a.port or int(ctx.setting("dashboard_port", 8765))
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(ctx))
    except OSError:
        die(f"端口 {port} 被占用了，换一个：python orch.py dashboard --port {port + 1}")
    url = f"http://127.0.0.1:{port}"
    print(f"✓ 看板已启动：{url}   （Ctrl+C 关闭）")
    if not a.no_open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n看板已关闭 ヾ(￣▽￣)Bye~")


DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>orch · 指挥台</title>
<style>
:root{
  --bg:#0D0F14; --panel:#121620; --card:#171C27; --line:#262C38; --line-2:#323A4A;
  --text:#E8E6E1; --muted:#8A90A0; --faint:#5C6475; --ok:#7BD88F; --bad:#F06A6A;
  --warn:#F2C46D; --user:#E8E6E1;
  --font-ui:"Segoe UI Variable Text", "Segoe UI", -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei UI", "Microsoft YaHei", sans-serif;
  --font-mono:"Cascadia Code", "SF Mono", Consolas, Menlo, "PingFang SC", "Microsoft YaHei UI", monospace;
}
*{box-sizing:border-box}
html,body{height:100%}
body{
  margin:0;overflow:hidden;color:var(--text);
  background-color:var(--bg);
  background-image:
    radial-gradient(ellipse at 50% 38%, rgba(13,15,20,0) 0%, rgba(13,15,20,.45) 58%, rgba(13,15,20,.94) 100%),
    radial-gradient(rgba(38,44,56,.35) 1px, transparent 1.2px);
  background-size:auto, 32px 32px;
  background-position:center, 0 0;
  font:13px/1.55 var(--font-ui);
  -webkit-font-smoothing:antialiased;
  display:flex;flex-direction:column;
}
button{font-family:inherit;font-size:13px;color:var(--text);background:var(--card);border:1px solid var(--line);border-radius:6px;padding:4px 10px;cursor:pointer;transition:border-color .15s,background .15s,color .15s}
button:hover{border-color:var(--line-2);background:#1B2130}
button.danger{color:var(--bad)}
button.danger:hover{border-color:var(--bad)}
button.ghost{background:transparent}
button[hidden]{display:none}
.num,.clock,.count b,.card-time,.ev-time,.chip,.focus-d,.d-sub,.stat-label,.buoy text{font-variant-numeric:tabular-nums}

/* ── 顶栏 ───────────────────────────────────── */
.topbar{flex:0 0 56px;height:56px;display:flex;align-items:center;gap:14px;padding:0 20px;border-bottom:1px solid var(--line);background:rgba(18,22,32,.74);backdrop-filter:blur(10px);position:relative;z-index:10}
.logo{font-family:var(--font-mono);font-size:20px;font-weight:700;line-height:1;letter-spacing:.4px}
.badge{font-size:12px;color:var(--muted);border:1px solid var(--line-2);border-radius:999px;padding:2px 9px;line-height:1.5}
.proj{font-size:13px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:280px}
.grow{flex:1 1 auto;min-width:8px}
.sync{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--faint);cursor:default}
.sync-dot{width:7px;height:7px;border-radius:50%;background:var(--ok);box-shadow:0 0 8px var(--ok);animation:pulse 2.4s ease-in-out infinite}
.sync.bad .sync-dot{background:var(--bad);box-shadow:0 0 8px var(--bad)}
.sync.bad{color:var(--bad)}
.counts{display:flex;align-items:baseline}
.count{display:flex;align-items:baseline;gap:5px;padding:0 12px}
.count+.count{border-left:1px solid var(--line)}
.count b{font-family:var(--font-mono);font-size:20px;font-weight:600;line-height:1}
.count span{font-size:12px;color:var(--muted)}
.clock{font-family:var(--font-mono);font-size:13px;color:var(--muted)}

/* ── 播报条 ─────────────────────────────────── */
.broadcast{flex:0 0 40px;height:40px;display:flex;align-items:center;gap:9px;padding:0 20px;border-bottom:1px solid var(--line);background:rgba(18,22,32,.55);position:relative;z-index:9}
.bc-dot{flex:none;width:8px;height:8px;border-radius:50%;background:var(--faint);box-shadow:0 0 9px currentColor}
#bc-text{font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.broadcast.clickable #bc-text{cursor:pointer;text-decoration:underline;text-decoration-style:dotted;text-underline-offset:3px}
#flow-toggle{margin-left:auto;font-size:12px;padding:2px 9px;background:transparent;color:var(--muted)}

/* ── 流转图 ─────────────────────────────────── */
.flow-wrap{position:relative;flex:0 0 300px;height:300px;border-bottom:1px solid var(--line);background:linear-gradient(180deg,rgba(18,22,32,.42),rgba(13,15,20,.05));overflow:hidden;transition:flex-basis .22s ease,height .22s ease,opacity .22s ease}
.flow-wrap.collapsed{flex-basis:0;height:0;border-bottom:0;opacity:0}
.flow-title{position:absolute;top:11px;left:20px;z-index:2;font-size:13px;color:var(--muted);letter-spacing:.14em}
.flow-tools{position:absolute;top:8px;right:16px;z-index:3;display:flex;align-items:center;gap:8px}
.seg{display:flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;background:var(--panel)}
.seg button{border:0;border-radius:0;background:transparent;color:var(--muted);font-size:12px;padding:3px 11px}
.seg button.on{background:var(--card);color:var(--text)}
#flow{display:block;width:100%;height:100%}
.node{cursor:default}
.node rect{fill:var(--card);stroke:var(--line);stroke-width:1;transition:stroke .15s}
.node:hover rect{stroke:var(--line-2)}
.n-name{fill:var(--text);font-family:var(--font-ui);font-size:15px;font-weight:600}
.n-role{fill:var(--muted);font-family:var(--font-ui);font-size:12px}
.node.busy{animation:nodeBreath 2.4s ease-in-out infinite}
.edge-line{fill:none;stroke:var(--line-2);stroke-width:1.4;stroke-dasharray:4 6;animation:dashflow 9s linear infinite}
.edge.need .edge-line{stroke:var(--line-2)}
.edge.stats .edge-line{stroke:var(--line-2);animation:none}
.edge.on .edge-line,.edge.recent .edge-line{stroke:var(--c);stroke-width:2;stroke-dasharray:none;filter:drop-shadow(0 0 6px var(--c));animation:none;opacity:1}
.edge.hl .edge-line{stroke:var(--c);stroke-width:2;stroke-dasharray:none;filter:drop-shadow(0 0 7px var(--c));opacity:1}
.buoy{cursor:pointer}
.buoy rect{fill:var(--card);stroke:var(--line-2);stroke-width:1}
.buoy:hover rect{stroke:var(--c)}
.buoy text{fill:var(--text);font-family:var(--font-ui);font-size:12px}
.stat-label{fill:var(--faint);font-family:var(--font-mono);font-size:12px;text-anchor:middle}
.stat-card{pointer-events:none}
.stat-card rect{fill:var(--card);stroke:var(--line);stroke-width:1}
.stat-card text{fill:var(--muted);font-family:var(--font-mono);font-size:12px;font-variant-numeric:tabular-nums}
.dotp{pointer-events:none}
@keyframes dashflow{to{stroke-dashoffset:-60}}
@keyframes nodeBreath{
  0%,100%{filter:drop-shadow(0 0 2px color-mix(in srgb,var(--c) 35%,transparent))}
  50%{filter:drop-shadow(0 0 10px color-mix(in srgb,var(--c) 80%,transparent))}
}
@keyframes pulse{50%{opacity:.4}}
@keyframes cardBreath{
  0%,100%{box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 18%,transparent)}
  50%{box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 80%,transparent)}
}

/* ── 下半区 ─────────────────────────────────── */
.workspace{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:14px;padding:14px 20px 18px}
.lanes{min-width:0;min-height:0;overflow-y:auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));grid-auto-rows:minmax(320px,1fr);gap:14px;align-content:stretch;padding-right:2px}
.lane{position:relative;display:flex;flex-direction:column;min-width:0;height:100%;min-height:0;max-height:none;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:box-shadow .15s}
.lane::before{content:"";flex:none;height:3px;background:var(--c)}
.lane.focus{box-shadow:0 0 0 1px var(--c),0 0 20px -8px var(--c)}
.lane-head{flex:none;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 8px;padding:10px 12px 9px;border-bottom:1px solid var(--line)}
.lane-name{grid-column:1;font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lane-role{grid-column:1;font-size:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chip{grid-column:2;grid-row:1 / span 2;align-self:center;font-family:var(--font-mono);font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:1px 7px;line-height:1.6}
.focus{flex:none;margin:10px 10px 0;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:rgba(23,28,39,.55)}
.focus.live{background:color-mix(in srgb,var(--c) 8%,transparent);border-color:color-mix(in srgb,var(--c) 26%,transparent)}
.focus-k{font-size:12px;color:var(--c);letter-spacing:.06em}
.focus-t{font-size:13px;margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word}
.focus-d{font-size:12px;color:var(--muted);margin-top:3px}
.focus.idle{font-size:12px;color:var(--faint)}
.cards{flex:1 1 auto;display:flex;flex-direction:column;gap:8px;padding:10px;overflow-y:auto;min-height:0}
.card{position:relative;border:1px solid var(--line);border-left:3px solid var(--faint);border-radius:8px;background:var(--card);padding:8px 10px 7px;cursor:pointer;transition:border-color .15s,background .15s}
.card:hover{border-color:var(--line-2);background:#1A202C}
.card.done{border-left-color:var(--ok)}
.card.failed,.card.lost{border-left-color:var(--bad)}
.card.running{border-left-color:var(--c);animation:cardBreath 2.4s ease-in-out infinite}
.card.sel{outline:1px solid var(--c);outline-offset:0}
.card-title{font-size:13px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word}
.card-meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:6px}
.card-tags{display:flex;flex-wrap:wrap;gap:4px;min-width:0;flex:1 1 auto}
.card-time{flex:0 0 auto;margin-left:auto;white-space:nowrap;font-family:var(--font-mono);font-size:12px;color:var(--faint)}
.tag{flex:none;font-size:12px;line-height:1.5;padding:0 6px;border:1px solid var(--line);border-radius:999px;color:var(--muted);white-space:nowrap}
.tag.ok{color:var(--ok);border-color:color-mix(in srgb,var(--ok) 45%,transparent)}
.tag.bad{color:var(--bad);border-color:color-mix(in srgb,var(--bad) 45%,transparent)}
.tag.warn{color:var(--warn);border-color:color-mix(in srgb,var(--warn) 45%,transparent)}
.empty{padding:18px 12px;text-align:center;font-size:12px;color:var(--faint)}
.events-panel{min-height:0;display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.panel-title{flex:none;padding:11px 14px;border-bottom:1px solid var(--line);font-size:15px;font-weight:600}
.events{min-height:0;overflow-y:auto;padding:5px 0}
.ev{display:grid;grid-template-columns:62px 14px minmax(0,1fr);gap:6px;align-items:start;padding:5px 14px;font-size:13px;line-height:1.45;cursor:pointer}
.ev:hover{background:rgba(255,255,255,.025)}
.ev-time{font-family:var(--font-mono);font-size:12px;color:var(--faint);padding-top:1px}
.ev-icon{font-size:12px;text-align:center;color:var(--muted)}
.ev.end.ok .ev-icon{color:var(--ok)}
.ev.end.bad .ev-icon{color:var(--bad)}
.ev.end.stop .ev-icon{color:var(--faint)}
.ev-text{min-width:0;word-break:break-word}
.ev .an{font-weight:600}

/* ── 抽屉 ───────────────────────────────────── */
.scrim{position:fixed;inset:0;z-index:20;background:rgba(5,7,10,.56);opacity:0;pointer-events:none;transition:opacity .2s}
.scrim.open{opacity:1;pointer-events:auto}
.drawer{position:fixed;top:0;right:0;bottom:0;z-index:21;width:min(840px,94vw);display:flex;flex-direction:column;background:var(--panel);border-left:1px solid var(--line-2);box-shadow:-24px 0 64px rgba(0,0,0,.5);transform:translateX(103%);transition:transform .22s ease}
.drawer.open{transform:none}
.dh{display:flex;align-items:flex-start;gap:12px;padding:14px 16px;border-bottom:1px solid var(--line)}
.dh .info{flex:1;min-width:0}
.d-title{font-size:15px;font-weight:600;word-break:break-word}
.d-sub{font-size:12px;color:var(--muted);margin-top:4px;word-break:break-word}
.dh-actions{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:6px}
.tabs{display:flex;gap:2px;padding:6px 12px 0;border-bottom:1px solid var(--line);overflow-x:auto}
.tabs button{border:0;border-bottom:2px solid transparent;border-radius:0;background:transparent;color:var(--muted);font-size:13px;padding:6px 10px;white-space:nowrap}
.tabs button.on{color:var(--text);border-bottom-color:var(--text)}
#d-body{flex:1 1 auto;min-height:0;margin:0;padding:14px 18px 28px;overflow:auto;background:var(--bg);font-family:var(--font-mono);font-size:12.5px;line-height:1.65;white-space:pre-wrap;word-break:break-word;font-variant-numeric:tabular-nums}
#d-body .lg-key{color:var(--muted)}
#d-body .lg-prefix{font-weight:600}
#d-body .lg-note{color:var(--faint)}

::-webkit-scrollbar{width:8px;height:8px}
::-webkit-scrollbar-thumb{background:#2A3140;border-radius:8px}
::-webkit-scrollbar-track{background:transparent}

@media (max-width:1099px){
  body{overflow:auto}
  .workspace{grid-template-columns:minmax(0,1fr);overflow:visible}
  .lanes{overflow:visible;grid-auto-rows:auto}
  .lane{height:auto;max-height:none}
  .cards{overflow:visible}
  .events-panel{max-height:420px}
}
@media (prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important}
  .dotp{display:none}
}
</style>
</head>
<body>
<header class="topbar">
  <span class="logo">orch</span>
  <span class="badge">指挥台</span>
  <span class="proj" id="proj"></span>
  <span class="grow"></span>
  <span class="sync" id="sync" title="每 1.5 秒同步"><span class="sync-dot"></span><span>同步</span></span>
  <div class="counts" id="counts"></div>
  <span class="clock" id="clock">--:--:--</span>
</header>

<div class="broadcast" id="broadcast">
  <span class="bc-dot" id="bc-dot"></span>
  <span id="bc-text">指挥台待命中 — 等待下一条指令</span>
  <button id="flow-toggle" hidden>展开</button>
</div>

<section class="flow-wrap" id="flow-wrap">
  <div class="flow-title">协作流转</div>
  <div class="flow-tools">
    <div class="seg" id="mode-seg">
      <button data-mode="live">实时</button><button data-mode="stats">统计</button>
    </div>
    <button class="ghost" id="collapse">收起</button>
  </div>
  <svg id="flow" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMid meet" role="img" aria-label="协作流转"></svg>
</section>

<div class="workspace">
  <div class="lanes" id="lanes"></div>
  <aside class="events-panel">
    <div class="panel-title">事件流</div>
    <div class="events" id="events"></div>
  </aside>
</div>

<div class="scrim" id="scrim"></div>
<aside class="drawer" id="drawer" aria-hidden="true">
  <div class="dh">
    <div class="info">
      <div class="d-title" id="d-title"></div>
      <div class="d-sub" id="d-sub"></div>
    </div>
    <div class="dh-actions">
      <button id="d-copy">复制</button>
      <button id="d-bottom" hidden>回到底部</button>
      <button id="d-stop" class="danger">中止任务</button>
      <button id="d-close">关闭</button>
    </div>
  </div>
  <div class="tabs" id="d-tabs"></div>
  <pre id="d-body"></pre>
</aside>

<script>
(() => {
"use strict";

const $ = id => document.getElementById(id);
const flowEl = $("flow");
const SVGNS = flowEl.namespaceURI;
const REDUCED_QUERY = "(prefers-reduced-motion: reduce)";

const KIND = {call:"调用", plan:"方案", dispatch:"派活", review:"审查", accept:"验收"};
const WF_LABEL = {plan:"并列方案", dispatch:"派活执行", review:"代码审查", accept:"交互验收", call:"通用调用"};
const STATUS_KAO = {
  running:"(ง •̀_•́)ง 全力推进中", queued:"(・ω・) 排队候场",
  done:"(๑•̀ㅂ•́)و✧ 圆满交付", failed:"(；´Д｀) 执行受挫",
  stopped:"(－_－) 已手动中止", lost:"(・_・?) 进程失联"
};
const STATUS_PLAIN = {
  running:"全力推进中", queued:"排队候场", done:"圆满交付",
  failed:"执行受挫", stopped:"已手动中止", lost:"进程失联"
};
const RETURN_IDS = new Set(["proposal","receipt","approved","rework","accepted","result","failed"]);

let state = {project:"", agents:[], runs:[], workflow:null};
let sel = null, tab = "log", logOff = 0, logText = "", logBusy = false;
let hoverKey = null, collapsed = false, statsMode = false, connected = true;
let stopUntil = 0, stopBusy = false, copyTimer = 0;
let flowSig = "", nodeRefs = new Map(), dotRefs = [], buoyRefs = [];
let rafId = 0, reduced = false, logSeq = 0;

const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const stripAnsi = s => String(s).replace(/\x1b\[[0-9;?]*[ -\/]*[@-~]/g, "").replace(/\x1b\][^\x07]*\x07/g, "");
const MISSING_FILE = "暂未生成该文件，任务完成后会自动出现";
const FILE_FORBIDDEN = "该路径不在可预览范围内";
const FILE_NET_ERR = "读取失败，请确认终端里的 dashboard 仍在运行";
const pad2 = n => String(n).padStart(2, "0");
const clamp = (v, lo, hi) => Math.min(Math.max(v, lo), hi);
const chars = s => Array.from(String(s ?? ""));
const cut = (s, n) => { const a = chars(s); return a.length > n ? a.slice(0, n).join("") + "…" : a.join(""); };
const fitText = (s, size, maxW, maxChars) => {
  const arr = chars(s);
  const limited = maxChars && arr.length > maxChars ? arr.slice(0, maxChars) : arr;
  const full = limited.join("");
  if (textWidth(full, size) <= maxW) return arr.length > limited.length ? full + "…" : full;
  const out = limited.slice();
  while (out.length && textWidth(out.join(""), size) + textWidth("…", size) > maxW) out.pop();
  return out.join("") + "…";
};
const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };

function parseTime(s) {
  if (!s) return null;
  const d = new Date(s);
  return isNaN(d.getTime()) ? null : d;
}
function fmtDur(start, end) {
  const a = parseTime(start);
  if (!a) return "-";
  const b = end ? parseTime(end) : new Date();
  let s = Math.max(0, Math.round(((b || a) - a) / 1000));
  if (s >= 3600) return Math.floor(s / 3600) + "h" + pad2(Math.floor((s % 3600) / 60)) + "m";
  return s >= 60 ? Math.floor(s / 60) + "m" + pad2(s % 60) + "s" : s + "s";
}
function hm(iso) {
  const d = parseTime(iso);
  return d ? pad2(d.getMonth() + 1) + "/" + pad2(d.getDate()) + " " + pad2(d.getHours()) + ":" + pad2(d.getMinutes()) : "";
}
function hms(iso) {
  const d = parseTime(iso);
  return d ? pad2(d.getHours()) + ":" + pad2(d.getMinutes()) + ":" + pad2(d.getSeconds()) : "";
}
function kindOf(r) {
  const kind = r.kind;
  if (kind === "plan" || kind === "dispatch" || kind === "review") return kind;
  if (kind === "run") {
    const title = String(r.title || "");
    if (String(r.out || "").startsWith("reviews/") || title.includes("验收") || title.toLowerCase().includes("accept")) return "accept";
  }
  return "call";
}
function runById(id) { return state.runs.find(r => r.id === id) || null; }
function agentColor(key) {
  const a = state.agents.find(x => x.key === key);
  if (a && a.color) return a.color;
  const n = ((state.workflow && state.workflow.nodes) || []).find(x => x.key === key);
  return (n && n.color) || "#5C6475";
}
function textWidth(s, size) {
  let w = 0;
  for (const ch of String(s)) w += /[\u0000-\u00ff]/.test(ch) ? size * 0.56 : size;
  return w;
}

/* ── 顶栏 / 播报 ───────────────────────────── */
function setSync(ok) {
  const el = $("sync");
  el.classList.toggle("bad", !ok);
  el.title = "每 1.5 秒同步";
  el.lastElementChild.textContent = ok ? "同步" : "失联";
}
function showBroadcast(text, color, runId, fullText) {
  const bc = $("bc-text");
  bc.textContent = text;
  bc.title = fullText || text;
  const dot = $("bc-dot");
  dot.style.background = color;
  dot.style.color = color;
  const bar = $("broadcast");
  bar.classList.toggle("clickable", !!runId);
  bar.onclick = runId ? () => openRun(runId) : null;
}
function renderBroadcast() {
  const wf = state.workflow;
  if (!wf) return showBroadcast("指挥台待命中 — 等待下一条指令", "var(--faint)", null);
  const run = wf.stage_run ? runById(wf.stage_run) : null;
  const roles = wf.roles || {};
  let text = "指挥台待命中 — 等待下一条指令", color = "var(--faint)", click = null, full = null;
  switch (wf.stage) {
    case "planning":
      text = "副指挥正在构思并列方案，完成后呈交你裁定";
      color = agentColor(roles.plan);
      break;
    case "waiting_decision":
      text = "两份方案已就位 — 等你拍板";
      color = "var(--warn)";
      break;
    case "dispatching":
      text = "派活单已下发，" + (run ? run.agent : roles.dispatch) + " 施工中";
      color = agentColor(run ? run.agent : roles.dispatch);
      break;
    case "accepting":
      text = "正在验收交互与文案";
      color = agentColor(run ? run.agent : roles.plan);
      break;
    case "reviewing":
      text = run && run.round ? "代码审查进行中（第 " + run.round + " 轮）" : "代码审查进行中";
      color = agentColor(run ? run.agent : roles.review);
      break;
    case "changes_requested":
      text = "审查提出修改意见，等待返工";
      color = "var(--bad)";
      break;
    case "approved":
      text = "审查通过，可以合并";
      color = "var(--ok)";
      break;
    case "working": {
      const who = run ? run.agent : "agent", title = run ? (run.title || "") : "";
      text = who + " 正在处理：" + cut(title, 36);
      full = who + " 正在处理：" + title;
      color = agentColor(run ? run.agent : "");
      break;
    }
    case "error":
      text = run ? run.agent + " 的任务失败了 — 点这里查看日志" : "最近一条任务失败了 — 点这里查看日志";
      color = "var(--bad)";
      click = wf.stage_run;
      break;
  }
  if (full == null) full = text;
  if (wf.active_count > 1 && !["idle","waiting_decision","approved","changes_requested","error"].includes(wf.stage)) {
    const more = " · 共 " + wf.active_count + " 项并行";
    text += more; full += more;
  }
  showBroadcast(text, color, click, full);
}
function renderTop() {
  $("proj").textContent = state.project || "";
  const c = {running:0, queued:0, done:0, failed:0, lost:0};
  for (const r of state.runs) if (Object.prototype.hasOwnProperty.call(c, r.status)) c[r.status]++;
  const abnormal = c.failed + c.lost;
  $("counts").innerHTML =
    '<div class="count"><b>' + c.running + '</b><span>执行中</span></div>' +
    '<div class="count"><b>' + c.queued + '</b><span>排队</span></div>' +
    '<div class="count"><b>' + c.done + '</b><span>已完成</span></div>' +
    '<div class="count"><b>' + abnormal + '</b><span>异常</span></div>';
}
function updateTabTitle() {
  const n = state.workflow ? state.workflow.active_count : 0;
  document.title = n > 0 ? "▶ (" + n + ") orch · 指挥台" : "orch · 指挥台";
}

/* ── 泳道 ───────────────────────────────────── */
function tags(r) {
  let out = '<span class="tag">' + KIND[kindOf(r)] + '</span>';
  if (r.verdict) {
    const ok = r.verdict === "APPROVE", bad = r.verdict === "REQUEST_CHANGES";
    out += '<span class="tag ' + (ok ? "ok" : bad ? "bad" : "") + '">' +
      (ok ? "审查通过" : bad ? "需返工" : "结论待定") + '</span>';
  }
  if (r.receipt_status) {
    const m = {done:["已交付","ok"], partial:["部分完成","warn"], blocked:["受阻","bad"]}[r.receipt_status] || [r.receipt_status, ""];
    out += '<span class="tag ' + m[1] + '">回执 · ' + esc(m[0]) + '</span>';
  }
  if (r.warning) out += '<span class="tag warn" title="' + esc(r.warning) + '">⚠ 注意</span>';
  return out;
}
function renderLanes() {
  const wf = state.workflow;
  if (!wf) return;
  const nodes = (wf.nodes || []).filter(n => n.key !== "user");
  const scroller = $("lanes");
  const gridTop = scroller.scrollTop;
  const scrolls = {};
  document.querySelectorAll(".lane").forEach(l => {
    const c = l.querySelector(".cards");
    if (c) scrolls[l.dataset.key] = c.scrollTop;
  });

  scroller.innerHTML = nodes.map(n => {
    const all = state.runs.filter(r => r.agent === n.key);
    const cur = all.find(r => r.status === "running") || all.find(r => r.status === "queued");
    const focus = cur
      ? '<div class="focus live" style="--c:' + n.color + '">' +
          '<div class="focus-k">' + (cur.status === "queued" ? "排队中" : "正在做") + '</div>' +
          '<div class="focus-t" title="' + esc(cur.title) + '">' + esc(cur.title) + '</div>' +
          '<div class="focus-d"><span data-live="' + esc(cur.started || cur.created || "") + '">' + fmtDur(cur.started || cur.created) + '</span> · ' + esc(STATUS_PLAIN[cur.status] || cur.status) + '</div>' +
        '</div>'
      : '<div class="focus idle">(｡-ω-)zzz 待命中</div>';
    const cards = all.slice(0, 40).map(r => {
      const dur = r.status === "running"
        ? '<span data-live="' + esc(r.started || r.created) + '">' + fmtDur(r.started || r.created) + '</span>'
        : fmtDur(r.started || r.created, r.ended);
      return '<div class="card ' + esc(r.status) + (sel === r.id ? " sel" : "") + '" data-id="' + esc(r.id) + '" style="--c:' + n.color + '" title="' + esc(r.title) + '">' +
        '<div class="card-title">' + esc(r.title) + '</div>' +
        '<div class="card-meta"><div class="card-tags">' + tags(r) + '</div>' +
        '<div class="card-time">' + hm(r.started || r.created) + ' · ' + dur + '</div></div>' +
      '</div>';
    }).join("");
    const empty = all.length ? "" : '<div class="empty">' +
      (n.key === wf.commander ? "主控在终端里指挥 · 派出的活见其他席位" : "还没有出场记录") + '</div>';
    return '<section class="lane" data-key="' + esc(n.key) + '" style="--c:' + n.color + '">' +
      '<div class="lane-head"><div class="lane-name" title="' + esc(n.label) + '">' + esc(n.label) + '</div>' +
      '<div class="lane-role" title="' + esc(n.role) + '">' + esc(n.role) + '</div>' +
      '<span class="chip" title="任务数">' + all.length + '</span></div>' +
      focus + '<div class="cards">' + cards + empty + '</div></section>';
  }).join("");

  scroller.querySelectorAll(".card").forEach(el => {
    el.onclick = () => openRun(el.dataset.id);
  });
  scroller.querySelectorAll(".lane").forEach(l => {
    const c = l.querySelector(".cards");
    if (c && scrolls[l.dataset.key] != null) c.scrollTop = scrolls[l.dataset.key];
    l.addEventListener("mouseenter", () => setHover(l.dataset.key));
    l.addEventListener("mouseleave", () => setHover(null));
  });
  scroller.scrollTop = gridTop;
  if (hoverKey) setHover(hoverKey);
}

/* ── 事件流 ─────────────────────────────────── */
function renderEvents() {
  const wf = state.workflow || {commander:"claude"};
  const evs = [];
  for (const r of state.runs) {
    const started = parseTime(r.started || r.created);
    if (started) evs.push({t:started, r, type:"start"});
    const ended = parseTime(r.ended);
    if (ended) evs.push({t:ended, r, type:"end"});
  }
  evs.sort((a, b) => b.t - a.t);
  const box = $("events");
  const top = box.scrollTop;
  if (!evs.length) {
    box.innerHTML = '<div class="empty">暂无动态 — 下发第一条任务后会在这里实时记录</div>';
    return;
  }
  box.innerHTML = evs.slice(0, 30).map(e => {
    const r = e.r;
    if (e.type === "start") {
      const from = wf.commander || "claude";
      return '<div class="ev start" data-run="' + esc(r.id) + '">' +
        '<span class="ev-time">' + hms(e.t.toISOString()) + '</span><span class="ev-icon">▶</span>' +
        '<span class="ev-text"><span class="an" style="color:' + agentColor(from) + '">' + esc(from) + '</span> → ' +
        '<span class="an" style="color:' + agentColor(r.agent) + '">' + esc(r.agent) + '</span> · ' +
        WF_LABEL[kindOf(r)] + ' · ' + esc(r.title) + '</span></div>';
    }
    const st = r.status;
    const icon = st === "done" ? "✓" : st === "stopped" ? "■" : "✗";
    const cls = st === "done" ? "ok" : st === "stopped" ? "stop" : "bad";
    return '<div class="ev end ' + cls + '" data-run="' + esc(r.id) + '">' +
      '<span class="ev-time">' + hms(e.t.toISOString()) + '</span><span class="ev-icon">' + icon + '</span>' +
      '<span class="ev-text"><span class="an" style="color:' + agentColor(r.agent) + '">' + esc(r.agent) + '</span> · ' +
      esc(STATUS_PLAIN[st] || st) + '</span></div>';
  }).join("");
  box.querySelectorAll(".ev").forEach(el => { el.onclick = () => openRun(el.dataset.run); });
  box.scrollTop = top;
}

/* ── 流转图 ─────────────────────────────────── */
function layoutNodes(nodes, commander) {
  const pos = new Map();
  const put = (key, x, y) => pos.set(key, {key, x, y});
  put("user", 130, 150);
  put(commander, 420, 150);
  const rest = nodes.filter(n => n.key !== "user" && n.key !== commander);
  const n = rest.length;
  if (n === 1) {
    put(rest[0].key, 920, 150);
  } else if (n > 1 && n <= 4) {
    rest.forEach((nd, i) => {
      const t = i / (n - 1);
      put(nd.key, 920 - 40 * Math.sin(Math.PI * t), 50 + 200 * t);
    });
  } else if (n > 4) {
    // 5 个以上时单列放不下 60 高的节点（会重叠），提前分两列。
    const half = Math.ceil(n / 2);
    rest.forEach((nd, i) => {
      const col = i < half ? 0 : 1;
      const idx = col === 0 ? i : i - half;
      const cnt = col === 0 ? half : n - half;
      const span = cnt === 1 ? 0 : Math.min(240, Math.max(200, (cnt - 1) * 60));
      const top = 150 - span / 2;
      put(nd.key, col === 0 ? 800 : 1050, cnt === 1 ? 150 : top + span * idx / (cnt - 1));
    });
  }
  return pos;
}
function pathFor(e, pos) {
  const a = pos.get(e.from), b = pos.get(e.to);
  if (!a || !b) return null;
  if (e.from === e.to) {
    const right = a.x + 120 + 130 <= 1192;
    const dir = right ? 1 : -1;
    const sx = a.x + 120 * dir;
    const up = Math.min(60, Math.max(18, a.y - 8));
    const down = Math.min(60, Math.max(18, 292 - a.y));
    return "M" + sx + "," + (a.y - 12) + " C" + (sx + 110 * dir) + "," + (a.y - up) + " " +
      (sx + 110 * dir) + "," + (a.y + down) + " " + sx + "," + (a.y + 12);
  }
  const isReturn = !e.need && RETURN_IDS.has(e.id);
  const up = !isReturn;
  const x1 = a.x + (up ? 120 : -120), y1 = a.y;
  const x2 = b.x + (up ? -120 : 120), y2 = b.y;
  const dir = up ? 1 : -1;
  const edgeY = up ? Math.min(y1, y2) : Math.max(y1, y2);
  const lift = Math.min(64, Math.max(22, up ? edgeY - 8 : 292 - edgeY));
  const dx = Math.abs(x2 - x1);
  const c = Math.min(dx * 0.42, 160);
  const s = x2 >= x1 ? 1 : -1;
  const c1x = x1 + c * s, c2x = x2 - c * s;
  const c1y = y1 - dir * lift, c2y = y2 - dir * lift;
  return "M" + x1 + "," + y1 + " C" + c1x + "," + c1y + " " + c2x + "," + c2y + " " + x2 + "," + y2;
}
function statsEdges() {
  const wf = state.workflow;
  const order = ["plan","dispatch","review","accept","call"];
  const map = new Map();
  for (const r of state.runs) {
    if (r.agent === wf.commander) continue;
    if (!map.has(r.agent)) map.set(r.agent, {agent:r.agent, counts:{}});
    const mine = map.get(r.agent);
    const kind = kindOf(r);
    mine.counts[kind] = (mine.counts[kind] || 0) + 1;
  }
  return [...map.values()]
    .sort((a, b) => a.agent.localeCompare(b.agent))
    .map(v => {
      const lines = order.filter(k => v.counts[k]).map(k => WF_LABEL[k] + " ×" + v.counts[k]);
      return {
        id: "stats-" + v.agent, from: wf.commander, to: v.agent, stats: true,
        label: lines.join(" · "), lines
      };
    });
}
function edgeKey(e) {
  if (e.need) return "need@need";
  if (e.stats) return "stats@" + e.to + "@" + (e.label || "");
  if (e.baseline) return "base@" + e.to;
  return (e.id || "edge") + "@" + (e.run_id || "");
}
function buoyText(e) {
  const fallback = e.run_id ? runById(e.run_id) : null;
  const started = e.started || (fallback && fallback.started);
  const ended = e.ended || (fallback && fallback.ended);
  return e.label + " · " + cut(e.title || (fallback && fallback.title) || "", 14) + " · " + fmtDur(started, e.recent ? ended : null);
}
function buildFlow(wf, edges) {
  const pos = layoutNodes(wf.nodes || [], wf.commander);
  nodeRefs = new Map();
  dotRefs = [];
  buoyRefs = [];
  const colors = new Set(["#323A4A"]);
  edges.forEach(e => {
    e.hlColor = e.need ? agentColor("user") : (e.stats || e.baseline) ? agentColor(e.to) : agentColor(e.from);
    e.color = e.need ? "var(--user)" : (e.stats || e.baseline) ? agentColor(e.to) : agentColor(e.from);
    e.marker = (e.active || e.recent) ? e.hlColor : "#323A4A";
    colors.add(e.marker);
    colors.add(e.hlColor);
  });
  let svg = "<defs>";
  for (const color of colors) {
    svg += '<marker id="m-' + color.replace("#", "").toLowerCase() + '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">' +
      '<path d="M0,0 L10,5 L0,10 L2.8,5 Z" fill="' + color + '"/></marker>';
  }
  svg += "</defs>";
  for (const e of edges) {
    const d = pathFor(e, pos);
    if (!d) continue;
    e.d = d;
    e.key = edgeKey(e);
    const cls = "edge" + (e.need ? " need" : "") + (e.stats ? " stats" : "") + (e.active ? " on" : "") + (e.recent ? " recent" : "");
    const marker = "url(#m-" + e.marker.replace("#", "").toLowerCase() + ")";
    const markerHl = "url(#m-" + e.hlColor.replace("#", "").toLowerCase() + ")";
    svg += '<g class="' + cls + '" data-key="' + esc(e.key) + '" data-from="' + esc(e.from) + '" data-to="' + esc(e.to) + '" data-marker="' + marker + '" data-marker-hl="' + markerHl + '" style="--c:' + e.color + '">' +
      '<path class="edge-line" d="' + d + '" marker-end="' + marker + '"/></g>';
  }
  for (const n of wf.nodes || []) {
    const p = pos.get(n.key);
    if (!p) continue;
    const nameText = fitText(n.label, 15, 200, 18);
    const roleText = fitText(n.role, 12, 200);
    svg += '<g class="node' + (n.busy ? " busy" : "") + '" data-key="' + esc(n.key) + '" style="--c:' + n.color + '">' +
      "<title>" + esc(n.label) + " · " + esc(n.role) + "</title>" +
      '<rect x="' + (p.x - 120) + '" y="' + (p.y - 30) + '" width="240" height="60" rx="30"/>' +
      '<circle cx="' + (p.x - 104) + '" cy="' + p.y + '" r="5" fill="' + n.color + '"/>' +
      '<text class="n-name" x="' + (p.x - 86) + '" y="' + (p.y - 2) + '">' + esc(nameText) + '</text>' +
      '<text class="n-role" x="' + (p.x - 86) + '" y="' + (p.y + 17) + '">' + esc(roleText) + '</text></g>';
  }
  flowEl.innerHTML = svg;

  flowEl.querySelectorAll(".node").forEach(g => {
    nodeRefs.set(g.dataset.key, g);
    g.addEventListener("mouseenter", () => setHover(g.dataset.key));
    g.addEventListener("mouseleave", () => setHover(null));
  });
  flowEl.querySelectorAll(".edge").forEach(g => {
    const e = edges.find(x => x.key === g.dataset.key);
    if (!e) return;
    const path = g.querySelector(".edge-line");
    let len = 0;
    try { len = path.getTotalLength(); } catch (err) { len = 0; }
    e.len = len;
    if (len > 0 && (e.active || e.recent) && !reduced) {
      const count = e.recent ? 1 : 3;
      for (let i = 0; i < count; i++) {
        const dot = document.createElementNS(SVGNS, "circle");
        dot.setAttribute("class", "dotp");
        dot.setAttribute("r", "3");
        dot.setAttribute("fill", "currentColor");
        dot.style.color = e.color;
        dot.style.filter = "drop-shadow(0 0 5px " + e.color + ")";
        g.appendChild(dot);
        dotRefs.push({path, len, off:i / count, el:dot});
      }
    }
    if (len > 0 && (e.active || e.recent)) {
      addBuoy(e, path, len);
    }
  });
  const need = edges.find(e => e.need);
  if (need && need.len > 0) {
    const g = flowEl.querySelector('[data-key="' + esc(need.key) + '"]');
    const path = g && g.querySelector(".edge-line");
    if (path) addStaticLabel(path, need.len, "需求");
  }
  if (statsMode) {
    const items = [];
    edges.filter(e => e.stats && e.len > 0).forEach(e => {
      const g = flowEl.querySelector('[data-key="' + esc(e.key) + '"]');
      const path = g && g.querySelector(".edge-line");
      if (path) items.push({path, len:e.len, lines:e.lines || []});
    });
    addStatCards(items, pos, wf.nodes || []);
  }
  if (hoverKey) setHover(hoverKey);
  startAnim();
  updateBuoys();
}
function addBuoy(e, path, len) {
  const mid = path.getPointAtLength(len / 2);
  const text = buoyText(e);
  const w = textWidth(text, 12) + 24;
  const x = clamp(mid.x - w / 2, 6, Math.max(6, 1194 - w));
  const y = mid.y - 11;
  const g = document.createElementNS(SVGNS, "g");
  g.setAttribute("class", "buoy");
  g.style.setProperty("--c", e.color);
  const rect = document.createElementNS(SVGNS, "rect");
  rect.setAttribute("x", x); rect.setAttribute("y", y);
  rect.setAttribute("width", w); rect.setAttribute("height", "22");
  rect.setAttribute("rx", "11");
  const txt = document.createElementNS(SVGNS, "text");
  txt.setAttribute("x", x + 12); txt.setAttribute("y", y + 15);
  txt.textContent = text;
  g.appendChild(rect); g.appendChild(txt);
  if (e.run_id) {
    g.addEventListener("click", ev => { ev.stopPropagation(); openRun(e.run_id); });
    g.style.cursor = "pointer";
  }
  flowEl.appendChild(g);
  buoyRefs.push({edge:e, text, rect, textEl:txt, mid, w});
}
function addStaticLabel(path, len, text) {
  const mid = path.getPointAtLength(len / 2);
  const t = document.createElementNS(SVGNS, "text");
  t.setAttribute("class", "stat-label");
  t.setAttribute("x", mid.x);
  t.setAttribute("y", mid.y - 7);
  t.textContent = text;
  flowEl.appendChild(t);
}
const STAT_CARD_H = 24, STAT_CARD_GAP = 6, STAT_CARD_PAD = 8;
function statCardWidth(text) {
  return Math.ceil(textWidth(text, 12)) + STAT_CARD_PAD * 2 + 2;
}
function addStatCards(items, pos, nodes) {
  const nodeBoxes = [];
  for (const n of nodes) {
    const p = pos.get(n.key);
    if (p) nodeBoxes.push({x:p.x - 120, y:p.y - 30, w:240, h:60});
  }
  const hit = (a, b, vgap, hgap) =>
    a.x < b.x + b.w + hgap && b.x < a.x + a.w + hgap &&
    a.y < b.y + b.h + vgap && b.y < a.y + a.h + vgap;
  const groups = items.map(it => {
    const sizes = (it.lines.length ? it.lines : [""]).map(t => ({t, w:statCardWidth(t)}));
    const w = Math.max(...sizes.map(s => s.w));
    const h = sizes.length * STAT_CARD_H + (sizes.length - 1) * STAT_CARD_GAP;
    const pt = it.path.getPointAtLength(it.len * 0.4);
    return {sizes, w, h, ptx:pt.x, pty:pt.y};
  }).filter(g => g.sizes.length);
  groups.sort((a, b) => a.pty - b.pty || a.ptx - b.ptx);

  const placed = [];
  for (const g of groups) {
    const maxY = Math.max(6, 294 - g.h);
    g.x = clamp(g.ptx - g.w / 2, 6, Math.max(6, 1194 - g.w));
    g.desired = clamp(g.pty - g.h / 2, 6, maxY);

    const findY = () => {
      const cands = [g.desired, 6, maxY];
      for (const q of placed.concat(nodeBoxes)) {
        if (g.x >= q.x + q.w + 2 || q.x >= g.x + g.w + 2) continue;
        cands.push(q.y - 6 - g.h, q.y + q.h + 6);
      }
      let best = null, bestCost = Infinity;
      for (const raw of cands) {
        if (raw < 6 || raw > maxY) continue;
        const box = {x:g.x, y:raw, w:g.w, h:g.h};
        if (placed.some(q => hit(box, q, 6, 2))) continue;
        if (nodeBoxes.some(q => hit(box, q, 0, 2))) continue;
        const cost = (raw < g.desired ? 1e6 : 0) + Math.abs(raw - g.desired);
        if (cost < bestCost) { bestCost = cost; best = raw; }
      }
      return best;
    };
    let y = findY();
    if (y == null) {
      // 40% 处太挤时，沿 x 方向就近找一个能放下、且不压节点的列。
      const xs = [];
      for (let x = 6; x <= Math.max(6, 1194 - g.w); x += 10) xs.push(x);
      xs.sort((a, b) => Math.abs(a - g.x) - Math.abs(b - g.x) || a - b);
      for (const x of xs) {
        g.x = x;
        y = findY();
        if (y != null) break;
      }
    }
    if (y == null) { g.x = clamp(g.ptx - g.w / 2, 6, Math.max(6, 1194 - g.w)); y = g.desired; }
    g.y = y;
    placed.push({x:g.x, y:g.y, w:g.w, h:g.h});

    let cy = g.y;
    for (const s of g.sizes) {
      const grp = document.createElementNS(SVGNS, "g");
      grp.setAttribute("class", "stat-card");
      const rect = document.createElementNS(SVGNS, "rect");
      rect.setAttribute("x", g.x);
      rect.setAttribute("y", cy);
      rect.setAttribute("width", s.w);
      rect.setAttribute("height", STAT_CARD_H);
      rect.setAttribute("rx", 6);
      const txt = document.createElementNS(SVGNS, "text");
      txt.setAttribute("x", g.x + STAT_CARD_PAD);
      txt.setAttribute("y", cy + 16);
      txt.textContent = s.t;
      grp.appendChild(rect); grp.appendChild(txt);
      flowEl.appendChild(grp);
      cy += STAT_CARD_H + STAT_CARD_GAP;
    }
  }
}
function updateBuoys() {
  for (const b of buoyRefs) {
    const text = buoyText(b.edge);
    if (text === b.text) continue;
    b.text = text;
    b.textEl.textContent = text;
    b.w = textWidth(text, 12) + 24;
    const x = clamp(b.mid.x - b.w / 2, 6, Math.max(6, 1194 - b.w));
    b.rect.setAttribute("width", b.w);
    b.rect.setAttribute("x", x);
    b.textEl.setAttribute("x", x + 12);
  }
}
function renderFlow() {
  if (!state.workflow) return;
  const wf = state.workflow;
  let edges = [{id:"need", from:"user", to:wf.commander, label:"需求", need:true}];
  if (!statsMode) {
    for (const n of wf.nodes || []) {
      if (n.key === "user" || n.key === wf.commander) continue;
      edges.push({id:"base", from:wf.commander, to:n.key, baseline:true});
    }
    (wf.active_edges || []).forEach(e => edges.push(Object.assign({}, e, {active:true})));
    (wf.recent_edges || []).forEach(e => edges.push(Object.assign({}, e, {recent:true})));
  } else {
    edges = edges.concat(statsEdges());
  }
  const sig = (wf.nodes || []).map(n => n.key + ":" + n.color + ":" + n.label).join("|") + "#" +
    edges.map(e => edgeKey(e)).join("|") + "#" + (statsMode ? "stats" : "live");
  if (sig !== flowSig) {
    buildFlow(wf, edges);
    flowSig = sig;
  } else {
    for (const n of wf.nodes || []) {
      const g = nodeRefs.get(n.key);
      if (!g) continue;
      g.classList.toggle("busy", !!n.busy);
    }
    const byKey = new Map(edges.map(e => [edgeKey(e), e]));
    for (const b of buoyRefs) {
      const fresh = byKey.get(edgeKey(b.edge));
      if (fresh) b.edge = fresh;
    }
    updateBuoys();
    if (hoverKey) setHover(hoverKey);
  }
}
function setHover(key) {
  hoverKey = key;
  flowEl.querySelectorAll(".edge").forEach(g => {
    const on = !!key && (g.dataset.from === key || g.dataset.to === key);
    g.classList.toggle("hl", on);
    const path = g.querySelector(".edge-line");
    const marker = on ? g.dataset.markerHl : g.dataset.marker;
    if (path && marker) path.setAttribute("marker-end", marker);
  });
  document.querySelectorAll(".lane").forEach(l => {
    l.classList.toggle("focus", !!key && l.dataset.key === key);
  });
}

/* ── 光点动画 ───────────────────────────────── */
function frame() {
  rafId = 0;
  if (document.hidden || reduced) return;
  const t = performance.now();
  for (const d of dotRefs) {
    if (!d.el.isConnected) continue;
    const phase = (t / 2200 + d.off) % 1;
    const pt = d.path.getPointAtLength(phase * d.len);
    d.el.setAttribute("cx", pt.x);
    d.el.setAttribute("cy", pt.y);
  }
  rafId = requestAnimationFrame(frame);
}
function startAnim() {
  if (!rafId && !reduced && !document.hidden) rafId = requestAnimationFrame(frame);
}
document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    if (rafId) { cancelAnimationFrame(rafId); rafId = 0; }
  } else {
    startAnim();
  }
});

/* ── 折叠 / 统计 ────────────────────────────── */
function applyCollapsed(save) {
  $("flow-wrap").classList.toggle("collapsed", collapsed);
  $("collapse").textContent = collapsed ? "展开" : "收起";
  $("flow-toggle").hidden = !collapsed;
  $("flow-toggle").textContent = "展开";
  if (save) lsSet("orch.collapsed", collapsed ? "1" : "0");
  if (!collapsed) { flowSig = ""; renderFlow(); }
}
function applyStats(save) {
  document.querySelectorAll("#mode-seg button").forEach(b => b.classList.toggle("on", (b.dataset.mode === "stats") === statsMode));
  if (save) lsSet("orch.stats", statsMode ? "1" : "0");
  flowSig = "";
  renderFlow();
}
$("collapse").onclick = () => { collapsed = !collapsed; applyCollapsed(true); };
$("flow-toggle").onclick = ev => { ev.stopPropagation(); collapsed = false; applyCollapsed(true); };
document.querySelectorAll("#mode-seg button").forEach(b => {
  b.onclick = () => { statsMode = b.dataset.mode === "stats"; applyStats(true); };
});

/* ── 时钟 ───────────────────────────────────── */
function tickClock() {
  const d = new Date();
  $("clock").textContent = pad2(d.getHours()) + ":" + pad2(d.getMinutes()) + ":" + pad2(d.getSeconds());
  document.querySelectorAll("[data-live]").forEach(el => {
    if (el.dataset.live) el.textContent = fmtDur(el.dataset.live);
  });
  updateBuoys();
  if (sel) renderDrawerHead();
}
setInterval(tickClock, 1000);

/* ── 抽屉 ───────────────────────────────────── */
function curRun() { return sel ? runById(sel) : null; }
function openRun(id) {
  if (!id || !runById(id)) return;
  sel = id;
  tab = "log"; logOff = 0; logText = ""; logBusy = false;
  $("d-body").textContent = "";
  $("drawer").classList.add("open");
  $("scrim").classList.add("open");
  $("drawer").setAttribute("aria-hidden", "false");
  stopUntil = 0; stopBusy = false;
  document.querySelectorAll(".card").forEach(c => c.classList.toggle("sel", c.dataset.id === id));
  renderDrawerHead(); renderTabs(); loadTab();
}
function closeDrawer() {
  $("drawer").classList.remove("open");
  $("scrim").classList.remove("open");
  $("drawer").setAttribute("aria-hidden", "true");
  document.querySelectorAll(".card.sel").forEach(c => c.classList.remove("sel"));
  sel = null;
}
function renderDrawerHead() {
  const r = curRun();
  if (!r) return;
  $("d-title").textContent = r.title || "（无标题）";
  const st = STATUS_KAO[r.status] || r.status;
  const elapsed = r.status === "running"
    ? '<span data-live="' + esc(r.started || "") + '">' + fmtDur(r.started) + '</span>'
    : fmtDur(r.started || r.created, r.ended);
  let sub = '<span class="num">' + esc(r.id) + '</span> · ' +
    '<span style="color:' + agentColor(r.agent) + '">' + esc(r.agent) + '</span> · ' +
    esc(st) + ' · 用时 ' + elapsed;
  if (r.exit_code != null) sub += ' · 退出码 ' + esc(r.exit_code);
  if (r.warning) sub += ' · <span style="color:var(--warn)">⚠ ' + esc(r.warning) + '</span>';
  if (r.error) sub += ' · <span style="color:var(--bad)">' + esc(r.error) + '</span>';
  $("d-sub").innerHTML = sub;
  const stop = $("d-stop");
  const active = r.status === "running" || r.status === "queued";
  stop.hidden = !active;
  stop.textContent = stopBusy ? "正在中止…" : (Date.now() < stopUntil ? "确认中止？" : "中止任务");
  $("d-bottom").hidden = tab !== "log";
}
function renderTabs() {
  const r = curRun();
  if (!r) return;
  const tabs = [["log","实时日志"], ["prompt","任务指令"]];
  if (r.out) tabs.push(["out","产出文档"]);
  if (r.receipt) tabs.push(["receipt","交付回执"]);
  if (r.task) tabs.push(["task","派活单"]);
  if (!tabs.some(t => t[0] === tab)) tab = "log";
  $("d-tabs").innerHTML = tabs.map(t =>
    '<button data-k="' + t[0] + '" class="' + (tab === t[0] ? "on" : "") + '">' + t[1] + '</button>'
  ).join("");
  $("d-tabs").querySelectorAll("button").forEach(b => {
    b.onclick = () => {
      tab = b.dataset.k; logOff = 0; logText = ""; logBusy = false;
      $("d-body").textContent = "";
      renderDrawerHead(); renderTabs(); loadTab();
    };
  });
  $("d-bottom").hidden = tab !== "log";
}
async function loadTab() {
  const r = curRun();
  if (!r) return;
  if (tab === "log") return loadLog(r);
  const path = {prompt:r.prompt_file, out:r.out, receipt:r.receipt, task:r.task}[tab];
  if (!path) return;
  const mySel = r.id, myTab = tab;
  let j = null, status = 0, netErr = false;
  try {
    const res = await fetch("/api/file?path=" + encodeURIComponent(path), {cache:"no-store"});
    status = res.status;
    if (res.ok) j = await res.json();
  } catch (e) { netErr = true; }
  if (sel !== mySel || tab !== myTab) return;
  const body = $("d-body");
  if (!j || j.error || typeof j.text !== "string") {
    body.textContent = !netErr && status === 404 ? MISSING_FILE
      : !netErr && status === 403 ? FILE_FORBIDDEN
      : FILE_NET_ERR;
    return;
  }
  let text = j.text;
  if (tab === "receipt") { try { text = JSON.stringify(JSON.parse(text), null, 2); } catch (e) {} }
  body.textContent = text;
  body.scrollTop = 0;
}
async function loadLog(r) {
  if (!r || logBusy) return;
  logBusy = true;
  const mySel = r.id, seq = ++logSeq;
  const body = $("d-body");
  const isFirst = logOff === 0;
  const atBottom = body.scrollTop + body.clientHeight >= body.scrollHeight - 24;
  let j = null;
  try {
    const res = await fetch("/api/log?id=" + encodeURIComponent(r.id) + "&offset=" + logOff, {cache:"no-store"});
    j = await res.json();
  } catch (e) { j = null; }
  if (seq !== logSeq || sel !== mySel || tab !== "log") { logBusy = false; return; }
  if (!j || j.error) { logBusy = false; return; }
  if (logOff !== 0 && j.offset < logOff) {
    body.textContent = ""; logText = ""; logOff = 0;
  }
  if (logOff === 0) {
    body.textContent = ""; logText = "";
    if (j.truncated) {
      const note = "── 已省略较早日志，以下为最新输出 ──\n";
      body.innerHTML = '<span class="lg-note">' + esc(note) + '</span>';
      logText = note;
    }
  }
  if (j.text) appendLog(j.text);
  logOff = j.offset || 0;
  if (isFirst || (atBottom && j.text)) body.scrollTop = body.scrollHeight;
  logBusy = false;
}
function logLineHTML(line) {
  const m = line.match(/^(\[[^\]\n]{1,32}\])(.*)$/);
  if (m) {
    const name = m[1].slice(1, -1);
    return '<span class="lg-prefix" style="color:' + agentColor(name) + '">' + esc(m[1]) + '</span>' + esc(m[2]);
  }
  if (/^[▶■]/.test(line)) return '<span class="lg-key">' + esc(line) + '</span>';
  return esc(line);
}
function appendLog(text) {
  const clean = stripAnsi(text).replace(/\r/g, "");
  logText += clean;
  $("d-body").insertAdjacentHTML("beforeend", clean.split("\n").map(logLineHTML).join("\n"));
}
async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (e) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (err) {}
    ta.remove();
  }
}
$("d-copy").onclick = async () => {
  const text = tab === "log" ? logText : $("d-body").textContent;
  await copyText(text || "");
  const b = $("d-copy");
  b.textContent = "已复制 ✓";
  clearTimeout(copyTimer);
  copyTimer = setTimeout(() => { b.textContent = "复制"; }, 1500);
};
$("d-bottom").onclick = () => {
  const body = $("d-body");
  body.scrollTop = body.scrollHeight;
};
$("d-close").onclick = closeDrawer;
$("scrim").onclick = closeDrawer;
document.addEventListener("keydown", e => { if (e.key === "Escape" && sel) closeDrawer(); });
$("d-stop").onclick = async () => {
  const r = curRun();
  if (!r || stopBusy) return;
  const btn = $("d-stop");
  const now = Date.now();
  if (now < stopUntil) {
    stopBusy = true; stopUntil = 0;
    btn.textContent = "正在中止…";
    try {
      await fetch("/api/stop?id=" + encodeURIComponent(r.id), {method:"POST", headers:{"X-Orch":"1"}});
    } catch (e) {}
    setTimeout(() => {
      stopBusy = false;
      if (curRun()) renderDrawerHead();
      poll();
    }, 700);
  } else {
    stopUntil = now + 3000;
    btn.textContent = "确认中止？";
    setTimeout(() => {
      if (!stopBusy && Date.now() >= stopUntil) {
        stopUntil = 0;
        if (curRun()) renderDrawerHead();
      }
    }, 3100);
  }
};

/* ── 轮询 ───────────────────────────────────── */
function apply(data) {
  state = {project:data.project || "", agents:data.agents || [], runs:data.runs || [], workflow:data.workflow || null};
  renderTop();
  renderLanes();
  renderEvents();
  renderFlow();
  renderBroadcast();
  updateTabTitle();
  if (sel) {
    renderDrawerHead();
    if (tab === "log") loadLog(curRun());
    else if ($("d-body").textContent === MISSING_FILE || $("d-body").textContent === FILE_NET_ERR) loadTab();
  }
}
async function poll() {
  try {
    const res = await fetch("/api/runs", {cache:"no-store"});
    if (!res.ok) throw new Error("HTTP " + res.status);
    const data = await res.json();
    connected = true;
    setSync(true);
    apply(data);
  } catch (e) {
    connected = false;
    setSync(false);
    showBroadcast("与 orch 失联，正在重连…（终端里的 dashboard 还开着吗？）", "var(--bad)", null);
  }
}

/* ── 启动 ───────────────────────────────────── */
reduced = window.matchMedia(REDUCED_QUERY).matches;
collapsed = lsGet("orch.collapsed") === "1";
statsMode = lsGet("orch.stats") === "1";
applyCollapsed(false);
document.querySelectorAll("#mode-seg button").forEach(b => b.classList.toggle("on", (b.dataset.mode === "stats") === statsMode));
try {
  window.matchMedia(REDUCED_QUERY).addEventListener("change", e => {
    reduced = e.matches;
    if (reduced) {
      if (rafId) { cancelAnimationFrame(rafId); rafId = 0; }
    } else {
      startAnim();
    }
    flowSig = "";
    renderFlow();
  });
} catch (e) {}
tickClock();
poll();
setInterval(poll, 1500);
})();
</script>
</body>
</html>
"""


# ───────────────────────── 命令行入口 ─────────────────────────

def main():
    p = argparse.ArgumentParser(prog="orch", description="多 agent 小总控 (ง •̀_•́)ง")
    p.add_argument("--root", help="项目根目录（默认：从当前目录向上找 agents.toml）")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="在当前目录初始化")
    sub.add_parser("doctor", help="检查配置和各个 CLI")

    s = sub.add_parser("run", help="通用调用某个 agent")
    s.add_argument("agent")
    s.add_argument("prompt", nargs="*", help="任务内容（也可以用 -f 或 stdin）")
    s.add_argument("-f", "--file", help="从文件读取任务内容")
    s.add_argument("--out", help="把 agent 的标准输出另存到这个文件")
    s.add_argument("--title", help="看板上显示的标题")
    s.add_argument("--bg", action="store_true", help="后台运行")

    s = sub.add_parser("plan", help="让 agent 独立出一份方案（输出到 plans/）")
    s.add_argument("prompt", nargs="*", help="需求描述")
    s.add_argument("-f", "--file", help="从文件读取需求")
    s.add_argument("--agent", help="默认见 agents.toml 的 default_plan_agent")
    s.add_argument("--bg", action="store_true")

    s = sub.add_parser("dispatch", help="把派活单发给 agent（默认后台）")
    s.add_argument("task", help="派活单路径，例如 tasks/login-api.md")
    s.add_argument("--to", help="默认见 default_dispatch_to")
    s.add_argument("--fg", action="store_true", help="前台运行")

    s = sub.add_parser("review", help="审查当前分支相对 base 的改动")
    s.add_argument("--base", default="main")
    s.add_argument("--working", action="store_true", help="审查未提交的改动（git diff HEAD）")
    s.add_argument("--agent")
    s.add_argument("--force", action="store_true", help="超过轮数上限也继续")
    s.add_argument("--bg", action="store_true")

    s = sub.add_parser("status", help="列出最近的任务")
    s.add_argument("-a", "--all", action="store_true")

    s = sub.add_parser("logs", help="查看某个任务的输出")
    s.add_argument("id")
    s.add_argument("-f", "--follow", action="store_true", help="持续跟踪直到结束")

    s = sub.add_parser("wait", help="等待任务结束")
    s.add_argument("ids", nargs="+")
    s.add_argument("--timeout", type=int, default=540, help="秒，默认 540")

    s = sub.add_parser("stop", help="停止任务")
    s.add_argument("id")

    s = sub.add_parser("dashboard", help="打开网页看板")
    s.add_argument("--port", type=int)
    s.add_argument("--no-open", action="store_true", help="不自动打开浏览器")

    s = sub.add_parser("_worker")
    s.add_argument("id")

    a = p.parse_args()
    ctx = Ctx(Path(a.root)) if a.root else (Ctx(Path.cwd()) if a.cmd == "init" else Ctx.find())
    {
        "init": cmd_init, "doctor": cmd_doctor, "run": cmd_run, "plan": cmd_plan,
        "dispatch": cmd_dispatch, "review": cmd_review, "status": cmd_status,
        "logs": cmd_logs, "wait": cmd_wait, "stop": cmd_stop,
        "dashboard": cmd_dashboard, "_worker": cmd_worker,
    }[a.cmd](ctx, a)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:  # 例如 status | head
        try:
            sys.stdout = open(os.devnull, "w")
        except Exception:
            pass
    except KeyboardInterrupt:
        sys.exit(130)
