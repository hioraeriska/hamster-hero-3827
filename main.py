"""Tiny hamster, hero shadow.

Copies the bundled original picture (a whole 1024x1024 JPEG
under 1 MiB) to the output directory as entry.png for the
wordless rescue bounty.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def checked_picture():
    path = os.path.join(HERE, "picture.jpg")
    with open(path, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        raise ValueError("picture.jpg is not a JPEG")
    if os.path.getsize(path) > 1024 * 1024:
        raise ValueError("picture.jpg exceeds 1 MiB")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(checked_picture(), dest)
    return dest


if __name__ == "__main__":
    main()
