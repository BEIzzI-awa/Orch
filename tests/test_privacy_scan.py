"""打包隐私扫描里那条给 GitHub 构建机的例外：只放行 pywinpty 自带的构建路径，别的照样报。"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

import check_privacy  # noqa: E402

USER_DIR = "current Windows user path"
PATTERNS = {rb"c:\users\runneradmin": USER_DIR, b"c:/users/runneradmin": USER_DIR}
VENDOR = rb"C:\Users\runneradmin\.cargo\registry\src\index.crates.io-1949cf8c6b5b557f\windows-0.61\src\lib.rs"
WINPTY = "_internal/winpty/_winpty.cp313-win_amd64.pyd"


class StripVendorBuildPathsTest(unittest.TestCase):
    def strip(self, where, data, username="runneradmin"):
        return check_privacy.strip_vendor_build_paths(where, data, username)

    def test_vendor_paths_are_removed_on_the_ci_runner(self):
        data, n = self.strip(WINPTY, b"\0" + VENDOR + b"\0" + VENDOR.replace(b"\\", b"/") + b"\0")
        self.assertEqual(n, 2)
        self.assertNotIn(b"runneradmin", data.lower())
        self.assertEqual(self.strip(WINPTY, VENDOR, "RunnerAdmin")[1], 1)   # 用户名不分大小写

    def test_other_usernames_get_no_exception(self):
        for username in ("feather", "", None):
            self.assertEqual(self.strip(WINPTY, VENDOR, username), (VENDOR, 0))

    def test_other_files_get_no_exception(self):
        for where in ("orch.exe", "_internal/base_library.zip", "_internal/winpty2/x.pyd", "winpty/x.pyd"):
            self.assertEqual(self.strip(where, VENDOR), (VENDOR, 0))

    def test_other_user_paths_in_the_same_file_stay(self):
        for leak in (rb"C:\Users\runneradmin\Documents\secret.txt", rb"C:\Users\runneradmin\.cargofoo\x",
                     rb"C:\Users\runneradmin", rb"C:\Users\runneradmin\.cargo"):
            data, n = self.strip(WINPTY, leak)
            self.assertEqual((data, n), (leak, 0), leak)


class ScanTest(unittest.TestCase):
    def bundle(self, files: dict[str, bytes]) -> Path:
        root = Path(tempfile.mkdtemp(prefix="orch-privacy-"))
        for name, data in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        return root

    def test_ci_runner_passes_with_only_vendor_paths(self):
        root = self.bundle({WINPTY: b"MZ" + VENDOR * 3, "readme.txt": b"hello"})
        count, hits = check_privacy.scan(root, PATTERNS, "runneradmin")
        self.assertEqual((count, hits), (2, []))

    def test_without_the_ci_username_the_same_bundle_is_reported(self):
        root = self.bundle({WINPTY: b"MZ" + VENDOR})
        self.assertEqual(check_privacy.scan(root, PATTERNS, "someone")[1], [(WINPTY, USER_DIR)])
        self.assertEqual(check_privacy.scan(root, PATTERNS)[1], [(WINPTY, USER_DIR)])   # 不传用户名 = 没有例外

    def test_real_leaks_still_fail_on_the_ci_runner(self):
        root = self.bundle({
            WINPTY: VENDOR + rb" C:\Users\runneradmin\AppData\Local\orch\state.json",
            "_internal/other.pyd": VENDOR,
        })
        hits = check_privacy.scan(root, PATTERNS, "runneradmin")[1]
        self.assertEqual(hits, [("_internal/other.pyd", USER_DIR), (WINPTY, USER_DIR)])


if __name__ == "__main__":
    unittest.main()
