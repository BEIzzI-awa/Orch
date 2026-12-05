# 派活单：v06 后端返工 1——工具版本号加缓存

类型：简单

## 背景
`orch.py` 的 `tools_report(ctx)` 每次都给 6 个工具各跑一次 `<exe> --version`。界面在安装进行时每 1.5 秒轮询一次 `GET /api/install`，等于每 1.5 秒起 6 个子进程（`claude --version` 单次就要约 1 秒），太重。

## 要做什么
1. 在 `orch.py` 里给版本号加缓存：模块级字典 `_version_cache: dict[str, tuple[float, str | None]]`，键是 `shutil.which` 找到的完整路径，值是 `(time.monotonic() 时间, 版本号)`。常量 `VERSION_TTL = 600`（秒）。
2. 抽一个函数 `tool_version(path: str) -> str | None`：缓存里有且没过期就直接返回；否则跑原来的 `_probe([path, "--version"], timeout=5.0)`，取第一行（退出码非 0 时为 None），写入缓存再返回。缓存的读写用一把 `threading.Lock()`。
3. `tools_report` 改为调用 `tool_version(path)`。
4. 安装队列里某一项安装结束（无论成功失败）时，清掉该工具对应路径的缓存（简单做法：清掉整个 `_version_cache`）。
5. 在 `tests/test_v06_backend.py` 末尾加一个测试类 `TestVersionCache`：
   - 同一路径连续调用 `tool_version` 两次，`_probe` 只被调用一次（用 `mock.patch.object(orch, "_probe", ...)` 计数）；
   - 把缓存里的时间改成 `time.monotonic() - 601` 后再调用，`_probe` 会再被调用；
   - 每个测试开始前清空 `orch._version_cache`。

## 接口（必须严格遵守）
```
VERSION_TTL = 600
_version_cache: dict[str, tuple[float, str | None]]
def tool_version(path: str) -> str | None
```
`tools_report` 的返回结构不变。

## 设计规范
- 纯后端，不涉及。

## 不要做
- 只改 `orch.py` 和 `tests/test_v06_backend.py`。不要碰 `dashboard.html`（另一张单在改）。
- 不要改 `tools_report` 返回的字段。

## 验收标准
- [ ] `python -m unittest tests.test_v06_backend` 全部通过

## 相关文件
- `orch.py`：搜 `def tools_report`（版本号在这里取）、`def _install_worker`（安装结束的地方）
