#!/usr/bin/env python3
"""Kitchen Perfumery entry: writes one beginner perfume recipe.

Stdlib only, no network. Deterministic output.
Usage:
    python3 main.py [--check] [output_path]
Default output path is /output/entry.txt.
"""

import os
import sys

RECIPE = """Beginner Black Opium-inspired perfume (~30 ml, 26 g)
Need: 0.1 g kitchen scale, clean glass bottle, pipettes/spoons, spray bottle, label.
Weigh into bottle (tare between each): coffee CO2 extract 0.6 g; vanilla absolute 1.0 g; jasmine absolute 0.4 g; orange blossom absolute 0.4 g; pear accord fragrance oil 0.5 g; pink pepper oil 0.2 g; patchouli oil 0.5 g; cedarwood oil 0.5 g (=4.1 g concentrate).
Add 21.9 g perfumer's alcohol (96% ethanol), half first; stir till thick vanilla/coffee dissolve, add rest, cap, shake 1 min. Total 26.0 g, ~16% concentrate (light eau de parfum).
Macerate dark/cool 3 weeks, shake daily week 1. If cloudy, filter via plain coffee filter into spray bottle; cure 1 more week. Darkening from coffee/vanilla is normal.
Safety: patch-test 1 drop on inner elbow, wait 24 h; skip if itch/redness. Avoid eyes and broken/irritated skin. Flammable: no flames/heat, never ingest, keep from children. Label ingredients+date; check suppliers' IFRA limits before wearing.
"""


def main(argv):
    check = "--check" in argv
    args = [a for a in argv[1:] if a != "--check"]
    out_path = args[0] if args else "/output/entry.txt"

    text = RECIPE
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    if not (1 <= n_chars <= 1000) or not text.strip():
        raise SystemExit(f"invalid entry: {n_chars} chars")

    if check:
        print(f"chars={n_chars} bytes={n_bytes}")
        print(text, end="")
        return 0

    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
