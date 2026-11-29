#!/usr/bin/env python3
import os
import shutil
import stat
import subprocess
import sys
import tarfile
import zipfile

BLOCKED_ROOT_PATHS = {
    "/",
    "/bin",
    "/boot",
    "/dev",
    "/etc",
    "/lib",
    "/lib64",
    "/opt",
    "/proc",
    "/root",
    "/run",
    "/sbin",
    "/srv",
    "/sys",
    "/usr",
    "/var",
}


def run(cmd: list[str], cwd: str | None = None) -> int:
    print(f"\n$ {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=cwd)
    return proc.returncode


def install_appimage(path: str, dest_root: str) -> int:
    apps_dir = os.path.expanduser("~/.local/share/applications")
    bin_dir = os.path.join(dest_root, "OSFastApps", "Bin")
    os.makedirs(apps_dir, exist_ok=True)
    os.makedirs(bin_dir, exist_ok=True)

    base_name = os.path.basename(path)
    dest_path = os.path.join(bin_dir, base_name)
    shutil.copy2(path, dest_path)

    mode = os.stat(dest_path).st_mode
    os.chmod(dest_path, mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    app_id = os.path.splitext(base_name)[0].lower().replace(" ", "-")
    desktop_file = os.path.join(apps_dir, f"{app_id}.desktop")
    with open(desktop_file, "w", encoding="utf-8") as f:
        f.write(
            f"[Desktop Entry]\n"
            f"Type=Application\n"
            f"Name={os.path.splitext(base_name)[0]}\n"
            f"Exec={dest_path}\n"
            f"Terminal=false\n"
            f"Categories=Utility;\n"
        )

    print(f"\nAppImage saved to: {dest_path}")
    print(f"App menu entry created: {desktop_file}")
    return 0


def run_inner_installer_if_present(folder: str) -> int:
    for root_dir, _, files in os.walk(folder):
        for candidate in ("install.sh", "setup.sh"):
            if candidate in files:
                script_path = os.path.join(root_dir, candidate)
                os.chmod(script_path, 0o755)
                return run(["bash", script_path], cwd=root_dir)
    return 0


def install_archive(path: str, dest_root: str) -> int:
    base = os.path.basename(path)
    clean_name = base[:-7] if base.lower().endswith(".tar.gz") else os.path.splitext(base)[0]

    extract_dir = os.path.join(dest_root, "OSFastApps", clean_name)
    os.makedirs(extract_dir, exist_ok=True)

    print(f"\nUnzipping {path} -> {extract_dir}")
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path, "r") as zf:
            zf.extractall(path=extract_dir)
    else:
        with tarfile.open(path, "r:gz") as tf:
            tf.extractall(path=extract_dir)

    print(f"Unzipped to: {extract_dir}")
    return run_inner_installer_if_present(extract_dir)


def install_deb(path: str) -> int:
    rc = run(["sudo", "dpkg", "-i", path])
    if rc != 0:
        print("\nFixing missing dependencies via apt...")
        rc = run(["sudo", "apt-get", "install", "-f", "-y"])
    return rc


def install_sh(path: str) -> int:
    os.chmod(path, 0o755)
    return run(["bash", path], cwd=os.path.dirname(path))


def main():
    if len(sys.argv) < 3:
        print("Usage: install_runner.py <file_path> <install_base_dir>")
        sys.exit(1)

    target = os.path.abspath(sys.argv[1])
    dest_root = os.path.abspath(sys.argv[2])

    if os.path.normpath(dest_root) in BLOCKED_ROOT_PATHS:
        print("Blocked: Root/system directory cannot be used as target.")
        sys.exit(1)

    if not os.path.isfile(target):
        print(f"Error: File not found: {target}")
        sys.exit(1)

    print("=" * 58)
    print("OS FAST INSTALLER")
    print(f"Selected file : {target}")
    print(f"Target base   : {dest_root}")
    print("=" * 58)

    lower = target.lower()
    if lower.endswith(".appimage"):
        rc = install_appimage(target, dest_root)
    elif lower.endswith(".zip") or lower.endswith(".tar.gz") or lower.endswith(".tgz"):
        rc = install_archive(target, dest_root)
    elif lower.endswith(".deb"):
        rc = install_deb(target)
    elif lower.endswith(".sh"):
        rc = install_sh(target)
    else:
        print(f"\nUnsupported file type: {os.path.basename(target)}")
        print("Supported types: .zip, .tar.gz, .tgz, .AppImage, .deb, .sh")
        sys.exit(1)

    print("\n" + "=" * 58)
    if rc == 0:
        print("DONE! Installation completed successfully.")
        print("You can now close this terminal and launch your app.")
    else:
        print(f"FINISHED WITH ERRORS (exit code {rc}).")
    print("=" * 58)
    sys.exit(rc)


if __name__ == "__main__":
    main()
