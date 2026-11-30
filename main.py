"""Entry for make.fun u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.

"Sunflower Nap": a tiny ginger kitten fast asleep, curled up inside a giant
sunflower bloom, golden petals cradling it like a bed, warm golden-hour light.

The picture was generated in-session with the media tool and committed as
entry.png (JPEG bytes, 1024x1024, ~190 KB — under the 1 MiB gate). This file
is the only thing the grader runs: it copies the pre-rendered image into the
output directory. Stdlib only — Pillow is not available in the grading
sandbox, so this program uses no PIL, no network, and no image decoding at
all; it just copies bytes.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
