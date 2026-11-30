#!/usr/bin/env python3
"""Purpose: Make ffmpeg and ffprobe available without root (agent executors run as nobody without them).
Uses a system copy when present; otherwise downloads a pinned static build, verifies its SHA-256 and
unpacks it under the user cache. Prints the directory to prepend to PATH.
Usage: export PATH="$(python3 ensure_ffmpeg.py):$PATH"
Last modified: 2026-11-30
"""
from __future__ import annotations

import hashlib
import os
import platform
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

URL = "https://johnvansickle.com/ffmpeg/old-releases/ffmpeg-6.0.1-amd64-static.tar.xz"
SHA256 = "28268bf402f1083833ea269331587f60a242848880073be8016501d864bd07a5"
VERSION = "6.0.1"


def target() -> Path:
    base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    return base / "call-recording-analysis" / f"ffmpeg-{VERSION}"


def main() -> None:
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        print(Path(shutil.which("ffmpeg")).parent)
        return
    directory = target()
    if (directory / "ffmpeg").exists() and (directory / "ffprobe").exists():
        print(directory)
        return
    if platform.system() != "Linux" or platform.machine() not in ("x86_64", "AMD64"):
        sys.exit("No ffmpeg on PATH and no pinned build for this platform; install ffmpeg and ffprobe.")
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory.parent) as scratch:
        archive = Path(scratch) / "ffmpeg.tar.xz"
        with urllib.request.urlopen(URL, timeout=120) as response, archive.open("wb") as out:
            shutil.copyfileobj(response, out)
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if digest != SHA256:
            sys.exit(f"Checksum mismatch for {URL}: {digest}; refusing to install.")
        with tarfile.open(archive) as tar:
            for member in tar.getmembers():
                name = Path(member.name).name
                if member.isfile() and name in ("ffmpeg", "ffprobe"):
                    source = tar.extractfile(member)
                    destination = directory / name
                    destination.write_bytes(source.read())
                    destination.chmod(0o755)
    print(directory)


if __name__ == "__main__":
    main()
