"""Wordless Standoff: a robot vacuum duels one stubborn sock at high noon.

The entry picture ships beside this program; running it copies the
picture to the output directory the harness points at. Two cowboy
hats, one raised brush, one sweating sock, and a lint tumbleweed
crossing the rug between them: nobody blinks, nobody speaks.
"""

import os
import shutil
from pathlib import Path

PICTURE_NAME = "standoff.png"
OUTPUT_NAME = "entry.png"


def picture_path() -> Path:
    return Path(__file__).resolve().parent / PICTURE_NAME


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / OUTPUT_NAME


def main() -> None:
    source = picture_path()
    if not source.is_file():
        raise SystemExit(f"missing entry picture: {source.name}")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
