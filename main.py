"""make.fun news-image entry — 4 December 2026.

Deterministic, offline, standard library only. Copies the bundled
editorial graphic (entry.png, 1024x1024, < 1 MiB) to /output/entry.png.
Running it twice produces byte-identical output.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
