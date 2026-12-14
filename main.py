"""Write one short make.fun entry text."""

import os
import sys
from pathlib import Path

TEXT = "Shot 14: Pip, the red-scarfed fox, turns her head. Seed 4417 and her sheet at weight 0.8 keep the scarf knot on the left. The same warm alto says 'hold on', rain SFX lands on her step, and 2x upscale plus 24 fps interpolation finish it."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
