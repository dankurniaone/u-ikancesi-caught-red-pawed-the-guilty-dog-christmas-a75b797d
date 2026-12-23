"""Caught Red-Pawed: copy the committed photo composite to the judge path.

entry.png is built from two freely licensed Wikimedia Commons photos
(see README.md for sources and licenses). This script only copies it,
using the standard library alone.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def write_entry() -> None:
    """Copy entry.png where the judge reads it, guarding each path."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir) / "entry.png")
    targets.append(Path("/output/entry.png"))
    targets.append(Path("output/entry.png"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE, target)
        except OSError:
            continue


if __name__ == "__main__":
    if not SOURCE.is_file():
        raise SystemExit("entry.png is missing next to main.py")
    write_entry()
    print(f"entry.png copied ({SOURCE.stat().st_size} bytes)")
