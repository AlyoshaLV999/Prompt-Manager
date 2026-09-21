"""Build a single-file desktop executable with PyInstaller."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    """Run PyInstaller with platform-neutral options."""

    root = Path(__file__).resolve().parent
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        print("PyInstaller 未安装，请先执行: python -m pip install -r requirements-build.txt")
        return 1
    command = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--windowed",
        "--name",
        "PromptManager",
        str(root / "launcher.py"),
    ]
    result = subprocess.run(command, cwd=root, check=False)
    if result.returncode == 0:
        print(f"构建完成，输出目录：{root / 'dist'}")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
