"""
build.py — RIDE packaging helper
=================================
Cleans previous build artefacts, then calls PyInstaller to produce a
self-contained binary in dist/RIDE/.

The script adds the project venv's site-packages to sys.path BEFORE
invoking PyInstaller so that dependencies are found even when the
system Python (rather than the activated venv) runs this file.

Runtime resource directories/files (data files, helper scripts, project
templates, themes, tutorials, settings, icon) are bundled alongside the
executable via --add-data, and --contents-directory "." keeps them flat
next to the binary (instead of PyInstaller 6's default _internal/
subfolder) so RIDE's existing __file__-relative and cwd-relative lookups
(templates_manager.py, tutorial_manager.py, helper_manager.py, etc.)
both keep working unmodified. A small run_RIDE.sh wrapper is written
into dist/RIDE/ so the app is always launched with its own folder as
the working directory.

Note: RIDE also requires a system Ruby installation (with irb) on the
machine it's deployed to - PyInstaller cannot bundle that.

Usage:
    python3 build.py          # with or without venv activated
"""

import os
import pathlib
import platform
import shutil
import stat
import sys

APP_NAME    = "RIDE"
ENTRY_POINT = "ride.py"
SCRIPT_DIR  = pathlib.Path(__file__).parent.resolve()

# Runtime resources that must ship next to the executable.
RESOURCE_DIRS  = ["data", "helpers", "projects", "templates", "themes", "tutorials"]
RESOURCE_FILES = ["settings.json", "Ride.png"]


# ──────────────────────────────────────────────────────────────────────
# 1. Ensure the venv site-packages are on sys.path so PyInstaller can
#    find all project dependencies regardless of how this script was run.
# ──────────────────────────────────────────────────────────────────────

def _inject_venv_paths() -> None:
    venv_dir = SCRIPT_DIR / "venv"
    if not venv_dir.exists():
        return
    py_ver = f"python{sys.version_info.major}.{sys.version_info.minor}"
    site_pkgs = venv_dir / "lib" / py_ver / "site-packages"
    if site_pkgs.exists() and str(site_pkgs) not in sys.path:
        sys.path.insert(0, str(site_pkgs))
        print(f"[build] Added venv site-packages to path: {site_pkgs}")

_inject_venv_paths()


# ──────────────────────────────────────────────────────────────────────
# 2. Now import PyInstaller (may come from venv after the path injection)
# ──────────────────────────────────────────────────────────────────────

import PyInstaller.__main__  # noqa: E402  (must be after path injection)


# ──────────────────────────────────────────────────────────────────────
# 3. Helpers
# ──────────────────────────────────────────────────────────────────────

def clean_build_dirs() -> None:
    print("Cleaning build directories...")
    for d in ["build", "dist"]:
        if os.path.exists(d):
            shutil.rmtree(d)


def get_args() -> list[str]:
    system = platform.system()
    sep    = ";" if system == "Windows" else ":"  # PyInstaller --add-data separator

    args = [
        "--name",    APP_NAME,
        "--clean",
        "--noconfirm",
        "--windowed",
        "--hidden-import", "PyQt6",
        "--contents-directory", ".",
    ]

    icon = SCRIPT_DIR / "Ride.png"
    if icon.exists():
        args += ["--icon", str(icon)]

    for d in RESOURCE_DIRS:
        src = SCRIPT_DIR / d
        if src.exists():
            args += ["--add-data", f"{src}{sep}{d}"]

    for f in RESOURCE_FILES:
        src = SCRIPT_DIR / f
        if src.exists():
            args += ["--add-data", f"{src}{sep}."]

    if system == "Darwin":
        args += ["--target-architecture", "universal2"]

    args.append(ENTRY_POINT)
    return args


def write_run_wrapper(dist_dir: pathlib.Path) -> None:
    """Write a run_<APP_NAME>.sh next to the binary that always cd's into
    its own directory first, so the app's cwd-relative resource lookups
    (templates/, themes/, tutorials/, temp/, etc.) resolve correctly no
    matter how it's launched."""
    if platform.system() == "Windows":
        return  # Windows already runs .exe with cwd = its own folder.

    wrapper = dist_dir / f"run_{APP_NAME}.sh"
    wrapper.write_text(
        "#!/bin/bash\n"
        'cd "$(dirname "$(readlink -f "$0")")"\n'
        f'exec "./{APP_NAME}" "$@"\n'
    )
    wrapper.chmod(wrapper.stat().st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)


# ──────────────────────────────────────────────────────────────────────
# 4. Build
# ──────────────────────────────────────────────────────────────────────

def build() -> None:
    clean_build_dirs()

    args = get_args()

    print(f"Building {APP_NAME} for {platform.system()} …")
    print()

    try:
        PyInstaller.__main__.run(args)
        write_run_wrapper(SCRIPT_DIR / "dist" / APP_NAME)
        print()
        print(f"Build complete!  →  dist/{APP_NAME}/  (launch via run_{APP_NAME}.sh)")
        print("Note: the target machine still needs a system Ruby (+ irb) install.")
    except Exception as exc:
        print(f"Build failed: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    build()
