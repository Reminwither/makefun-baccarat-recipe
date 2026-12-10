#!/usr/bin/env python3
"""Write the make.fun competition entry to entry.txt.

Contract
--------
* Output directory: the value of the ``MAKEFUN_OUTPUT_DIR`` environment
  variable when set, otherwise ``/output``.
* File written: ``<output_dir>/entry.txt`` using UTF-8 encoding.
* Contents: exactly ``ENTRY_TEXT`` -- no leading or trailing whitespace and
  no trailing newline.  The text is 763 characters, within the 1000
  character cap.
* The output directory is created if it does not already exist.

Only the Python standard library is used.
"""

import os

ENTRY_TEXT = (
    "Baccarat Rouge 540, inspired-by home blend (not the commercial formula). "
    "Concentrate, 100 drops of 10% dilutions in perfumer's alcohol unless neat: "
    "ethyl maltol (sugar cane) 25, ambroxan 25, Iso E Super (amberwood) 20, "
    "hedione (jasmine lift) 12, safraleine (saffron) 5, jasmine absolute 5, "
    "cedarwood 3, fir balsam 2, oakmoss 2, ambergris accord 1. "
    "Add base first, then heart, saffron/jasmine last; rest 48h. "
    "Dilute 2ml concentrate + 8ml perfumer's alcohol (20% extrait), macerate "
    "3-4 weeks cool/dark, shaking weekly; it should turn from sharp-sweet to "
    "warm, airy amber. Patch-test, respect supplier/IFRA limits (esp. oakmoss), "
    "keep from flame. Wear 1-2 sprays on pulse points; store capped, cool and "
    "dark. Too much cotton candy? Cut ethyl maltol to 18 next batch."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def write_entry(output_dir=None):
    """Write ``ENTRY_TEXT`` to ``entry.txt`` and return the file path."""
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main():
    path = write_entry()
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
