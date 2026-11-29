from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules


build_dir = Path(SPECPATH).resolve()
root = build_dir.parent
icon = str(build_dir / "orch.ico")

hiddenimports = [
    "webview.platforms.edgechromium",
    "webview.platforms.winforms",
    "clr",
    "clr_loader",
    "pythonnet",
    "pystray._win32",
    *collect_submodules("clr_loader"),
    *collect_submodules("pythonnet"),
]

# The webview hook collects the Windows assemblies and native loaders in lib/.
# Keep the JS and managed Python.NET assemblies at their package-relative paths.
datas = [
    (str(root / "dashboard.html"), "."),
    *collect_data_files("webview", subdir="js"),
    *collect_data_files("pythonnet", subdir="runtime"),
    *collect_data_files("clr_loader"),
]
for character in ("claude", "chatgpt", "gemini", "deepseek"):
    directory = root / "assets" / "characters" / character
    datas.extend((str(path), directory.relative_to(root).as_posix())
                 for path in sorted(directory.glob("*.webp")) if path.is_file())

cli = Analysis(
    [str(root / "orch.py")],
    pathex=[str(root)],
    datas=datas,
    hiddenimports=[*hiddenimports, "desktop"],
)
desktop = Analysis(
    [str(root / "desktop.py")],
    pathex=[str(root)],
    datas=datas,
    hiddenimports=hiddenimports,
)

cli_exe = EXE(
    PYZ(cli.pure),
    cli.scripts,
    exclude_binaries=True,
    name="orch",
    console=True,
    contents_directory="_internal",
    icon=icon,
    upx=False,
)
desktop_exe = EXE(
    PYZ(desktop.pure),
    desktop.scripts,
    exclude_binaries=True,
    name="orch-desk",
    console=False,
    contents_directory="_internal",
    icon=icon,
    upx=False,
)

collect = COLLECT(
    cli_exe,
    desktop_exe,
    cli.binaries,
    desktop.binaries,
    cli.datas,
    desktop.datas,
    name="Orch",
    upx=False,
)
