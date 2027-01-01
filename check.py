"""Verify the original certificate archive in a temporary directory, using only local inputs."""
from pathlib import Path
import hashlib
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "certificates.zip"
EXPECTED = "acccc10fbdf68ab8cc22276d583d6e8e8879eda0e03ad6423ebe8a61a4c66812"
if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--quick"], ["--rebuild"]):
        raise SystemExit("Usage: python3 check.py [--quick | --rebuild]")
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    if hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("The certificate archive differs from this release.")
    with tempfile.TemporaryDirectory(prefix="cube-") as tmp, ZipFile(ARCHIVE) as z:
        root = Path(tmp).resolve()
        for name in z.namelist():
            dest = (root / name).resolve()
            if not dest.is_relative_to(root):
                raise ValueError("Unexpected archive path")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(name))
        entry, = root.glob("*/verify.py")
        manifest = entry.with_name("SHA256SUMS.txt")
        for line in manifest.read_text(encoding="utf8").splitlines():
            digest, rel = line.split("  ", 1)
            path = (entry.parent / rel).resolve()
            if not path.is_relative_to(root) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError("Mismatch in " + rel)
        print("PASS  Release archive and internal checksums", flush=True)
        subprocess.run([sys.executable, "-ISB", "-X", "utf8", entry.name, *sys.argv[1:]],
                       cwd=entry.parent, check=True)
