"""Entry point for the news-image-20261126 front page.

Copies the pre-rendered front page (entry.png, drawn by render_v1.py)
to the output path the grader provides. The page itself is built at
authoring time; this entrypoint only moves the finished file, so both
runs write identical bytes. Offline, standard library only.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"missing entry image: {src}")
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
