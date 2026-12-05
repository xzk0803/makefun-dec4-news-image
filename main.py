"""make.fun news-image entry — 4 December 2026.

Deterministic, offline, standard library only. Copies the bundled
editorial graphic (entry.png, 1024x1024, < 1 MiB) to /output/entry.png.
Running it twice produces byte-identical output.
"""
import hashlib
import os
import shutil
import sys


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256_file(dst) != sha256_file(src):
        print(f"error: {dst} does not match {src} after copy", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
