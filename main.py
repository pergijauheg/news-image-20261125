"""Entry program for news-image-20261125 (Python 3.13, standard library
only). Copies the bundled entry.png to /output/entry.png.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output."""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
