"""Caught red-pawed: write the guilty dog picture where the judge reads it.

The picture itself is entry.png, an original illustration drawn for this
entry and shipped in the repo. This program only copies it to the output
folder, using the standard library alone.
"""

import os
import shutil


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    seen = set()
    unique = []
    for folder in dirs:
        key = os.path.abspath(folder)
        if key not in seen:
            seen.add(key)
            unique.append(folder)
    return unique


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png is missing beside main.py")
    written = 0
    for folder in output_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            shutil.copyfile(source, os.path.join(folder, "entry.png"))
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.png to any output folder")


if __name__ == "__main__":
    main()
