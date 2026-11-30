#!/usr/bin/env python3
"""Check or install tiexin-cli for tiexin-doc workflows."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple


def os_key() -> str:
    system = platform.system().lower()
    machine = platform.machine().lower()
    if system == "windows":
        return "windows"
    if system == "darwin":
        if machine.startswith("arm") or machine.startswith("aarch64"):
            return "macOS-arm"
        if machine.startswith(("x86_64", "amd64", "i386", "i686")):
            return "macOS-intel"
        return f"macOS-{machine}"
    if system == "linux":
        if machine.startswith(("x86_64", "amd64")):
            return "linux"
        raise SystemExit(
            f"unsupported Linux architecture for tiexin-cli install: {machine}; "
            "only linux/amd64 is currently published"
        )
    raise SystemExit(f"unsupported OS for tiexin-cli install: {platform.system()} {machine}")


def default_install_dir() -> Path:
    if platform.system().lower() == "windows":
        return Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local"))) / "tiexin-cli" / "bin"
    return Path.home() / ".tiexin-cli" / "bin"


def default_exe() -> Path:
    name = "tiexin-cli.exe" if platform.system().lower() == "windows" else "tiexin-cli"
    return default_install_dir() / name


def find_cli() -> Optional[Path]:
    found = shutil.which("tiexin-cli")
    if found:
        return Path(found)
    exe = default_exe()
    if exe.exists():
        return exe
    return None


def run(cmd: List[str], timeout: int = 60) -> Tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=timeout,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def version_of(exe: Path) -> str:
    code, out, err = run([str(exe), "--version"], timeout=15)
    if code != 0:
        return f"error: {err or out}"
    return out


def version_url(key: str) -> str:
    return (
        "https://toca-inner.17usoft.com/openai-helper/openclaw/cli/version/check"
        f"?component=tiexin-cli&os={key}"
    )


def load_json(url: str, timeout: int) -> dict:
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download(url: str, target: Path, timeout: int) -> None:
    with urllib.request.urlopen(url, timeout=timeout) as resp, target.open("wb") as fh:
        shutil.copyfileobj(resp, fh)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def update_path_hint(install_dir: Path) -> str:
    return f"PATH was not changed; rerun install with --update-path or use commandPath directly: {install_dir}"


def path_is_active(install_dir: Path, path_value: Optional[str] = None) -> bool:
    raw_path = os.environ.get("PATH", "") if path_value is None else path_value
    install = os.path.normcase(os.path.normpath(str(install_dir)))
    return any(
        os.path.normcase(os.path.normpath(entry.strip().strip('"'))) == install
        for entry in raw_path.split(os.pathsep)
        if entry.strip()
    )


def shell_profile_paths(shell: str, home: Path) -> List[Path]:
    shell_name = Path(shell).name.lower()
    if shell_name == "zsh":
        return [home / ".zprofile", home / ".zshrc"]
    if shell_name == "bash":
        return [home / ".bash_profile", home / ".bashrc"]
    return [home / ".profile"]


def shell_path_entry(install_dir: Path, home: Path) -> str:
    try:
        relative = install_dir.resolve().relative_to(home.resolve())
    except ValueError:
        return str(install_dir)
    return "$HOME/" + relative.as_posix()


def ensure_shell_profile_path(profile_path: Path, install_dir: Path, home: Path) -> bool:
    entry = shell_path_entry(install_dir, home)
    line = f'export PATH="{entry}:$PATH"'
    existing = profile_path.read_text(encoding="utf-8") if profile_path.exists() else ""
    if line in existing or str(install_dir) in existing:
        return False
    profile_path.write_text(existing.rstrip("\n") + f'\n\n# tiexin-cli\n{line}\n', encoding="utf-8")
    return True


def broadcast_windows_environment_change() -> bool:
    if platform.system().lower() != "windows":
        return False
    try:
        import ctypes

        result = ctypes.c_size_t()
        ctypes.windll.user32.SendMessageTimeoutW(
            0xFFFF,
            0x001A,
            0,
            "Environment",
            0x0002,
            5000,
            ctypes.byref(result),
        )
        return True
    except (AttributeError, OSError):
        return False


def update_user_path(install_dir: Path) -> Dict[str, object]:
    install = str(install_dir)
    if platform.system().lower() == "windows":
        ps = (
            "$p=[Environment]::GetEnvironmentVariable('Path','User');"
            f"$d='{install}';"
            "if(-not ($p -split ';' | Where-Object { $_ -ieq $d })) {"
            "[Environment]::SetEnvironmentVariable('Path', (($p,$d | Where-Object { $_ }) -join ';'), 'User')"
            "}"
        )
        completed = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps],
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            check=False,
        )
        if completed.returncode != 0:
            raise SystemExit(f"failed to update Windows User PATH: {completed.stderr.strip()}")
        broadcast = broadcast_windows_environment_change()
        return {
            "pathPersisted": True,
            "pathProfiles": ["Windows User PATH"],
            "pathBroadcast": broadcast,
            "pathMessage": "updated Windows User PATH; restart existing terminals or IDE/Agent sessions",
        }

    home = Path.home()
    profiles = shell_profile_paths(os.environ.get("SHELL", ""), home)
    for profile in profiles:
        ensure_shell_profile_path(profile, install_dir, home)
    return {
        "pathPersisted": True,
        "pathProfiles": [str(profile) for profile in profiles],
        "pathBroadcast": False,
        "pathMessage": "updated shell profiles; restart existing terminals or IDE/Agent sessions",
    }


def doctor(args: argparse.Namespace) -> int:
    exe = find_cli()
    result: Dict[str, object] = {
        "os": platform.system(),
        "machine": platform.machine(),
        "osKey": None,
        "found": bool(exe),
        "path": str(exe) if exe else None,
        "defaultPath": str(default_exe()),
        "version": version_of(exe) if exe else None,
    }
    try:
        result["osKey"] = os_key()
    except SystemExit as exc:
        result["osKeyError"] = str(exc)
    if exe and args.check_auth:
        code, out, err = run([str(exe), "auth", "status", "--check", "--json"], timeout=45)
        result["authStatusExitCode"] = code
        result["authStatus"] = json.loads(out) if code == 0 and out.startswith("{") else None
        result["authStatusError"] = err if code != 0 else None
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if exe else 2


def parse_json_output(value: str) -> object:
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def reuse_existing_cli(exe: Path, args: argparse.Namespace) -> int:
    install_dir = exe.parent
    code, out, err = run(
        [str(exe), "upgrade", "--check", "--format", "json"],
        timeout=args.timeout,
    )
    path_result = update_user_path(install_dir) if args.update_path else {
        "pathPersisted": False,
        "pathProfiles": [],
        "pathBroadcast": False,
        "pathMessage": update_path_hint(install_dir),
    }
    result = {
        "installed": False,
        "reused": True,
        "forceReinstall": False,
        "version": version_of(exe),
        "path": str(exe),
        "commandPath": str(exe),
        "pathActive": path_is_active(install_dir),
        "restartRequired": not path_is_active(install_dir),
        "upgradeCheckExitCode": code,
        "upgradeCheck": parse_json_output(out) if out else None,
        "upgradeCheckError": err if code != 0 else None,
        **path_result,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if code != 0:
        print(
            "existing tiexin-cli was preserved because automatic reinstall is disabled; "
            "repair explicitly with install --force-reinstall",
            file=sys.stderr,
        )
    return code


def install(args: argparse.Namespace) -> int:
    key = os_key()
    install_dir = Path(args.install_dir).expanduser() if args.install_dir else default_install_dir()
    target = install_dir / ("tiexin-cli.exe" if key == "windows" else "tiexin-cli")
    if not args.force_reinstall:
        existing = target if target.exists() else find_cli()
        if existing:
            return reuse_existing_cli(existing, args)

    url = args.version_url or version_url(key)
    info = load_json(url, args.timeout)
    data = info.get("data", info)
    artifact = data.get("artifact") or {}
    download_url = artifact.get("downloadUrl")
    expected_sha = artifact.get("sha256")
    if not download_url or not expected_sha:
        raise SystemExit(f"version service response missing artifact: {json.dumps(info, ensure_ascii=False)}")
    print(json.dumps({
        "versionUrl": url,
        "target": str(target),
        "latestVersion": data.get("latestVersion"),
        "downloadUrl": download_url,
        "sha256": expected_sha,
        "dryRun": args.dry_run,
        "forceReinstall": args.force_reinstall,
    }, ensure_ascii=False, indent=2))
    if args.dry_run:
        return 0
    install_dir.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix="tiexin-cli-", suffix=".download", dir=str(install_dir))
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        download(download_url, temp_path, args.timeout)
        actual = sha256_file(temp_path)
        if actual.lower() != expected_sha.lower():
            raise SystemExit(f"sha256 mismatch: got {actual}, want {expected_sha}")
        if key != "windows":
            temp_path.chmod(temp_path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        temp_path.replace(target)
    finally:
        if temp_path.exists():
            temp_path.unlink()
    code, out, err = run([str(target), "--version"], timeout=20)
    if code != 0:
        raise SystemExit(f"installed binary smoke test failed: {err or out}")
    path_result = update_user_path(install_dir) if args.update_path else {
        "pathPersisted": False,
        "pathProfiles": [],
        "pathBroadcast": False,
        "pathMessage": update_path_hint(install_dir),
    }
    path_active = path_is_active(install_dir)
    print(json.dumps({
        "installed": True,
        "version": out,
        "path": str(target),
        "commandPath": str(target),
        "pathActive": path_active,
        "restartRequired": not path_active,
        **path_result,
    }, ensure_ascii=False, indent=2))
    return 0


def extract_fid(args: argparse.Namespace) -> int:
    from urllib.parse import urlparse, parse_qs

    parsed = urlparse(args.url)
    fid = parse_qs(parsed.query).get("fid", [""])[0]
    if not fid:
        raise SystemExit("URL does not contain fid")
    print(fid)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="tiexin-doc helper for tiexin-cli checks and install")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("doctor")
    p.add_argument("--check-auth", action="store_true")
    p.set_defaults(func=doctor)

    p = sub.add_parser("install")
    p.add_argument("--install-dir", default="")
    p.add_argument("--version-url", default="")
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--update-path", action="store_true")
    p.add_argument("--force-reinstall", action="store_true")
    p.set_defaults(func=install)

    p = sub.add_parser("extract-fid")
    p.add_argument("url")
    p.set_defaults(func=extract_fid)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
