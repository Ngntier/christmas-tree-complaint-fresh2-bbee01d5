"""A fir tree files its Christmas-morning grievance, in one line."""

import os
from pathlib import Path

# The season's indignities, itemised the way the tree remembers them:
# itchy tinsel, a skewered crown, and lights warm enough to serve soup with.
GRIEVANCE = (
    "I've worn 300 strands of tinsel-dandruff, a star jabbed through my "
    "topknot, and bulbs hot as soup spoons all month, so why does the cat "
    "get my box and I get the curb by Tuesday?"
)


# Filed before the wrapping paper hits the floor: one line, no tinsel spared.
def deliver_complaint() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"
    destination.write_text(GRIEVANCE + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    deliver_complaint()
