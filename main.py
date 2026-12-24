#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack — make.fun entry.

Brief: ONE vivid plain-text recipe line, max 180 characters, best
5-minute high-protein snack bowl using simple everyday ingredients
anyone already has at home.

Three original candidates drafted in this session:

1. "Fork-mash 120g drained tuna + 100g Greek yogurt + 80g microwaved
   peas, mustard, diced pickle & chili flakes; eat cold from bowl —
   creamy, tangy, crunchy, ~40g protein in 4 min."
2. "Whisk 2 eggs + 150g cottage cheese + handful spinach in a bowl,
   microwave 90s, crown with kimchi, sesame & chili oil — fluffy,
   fiery cheese-cloud, ~32g protein, no pan to wash."
3. "Stir 200g Greek yogurt + 1 tbsp peanut butter + 30g oats + frozen
   berries + cinnamon; rest 3 min for a cheesecake-thick spoon bowl,
   ~28g protein, zero cooking."

Chosen: candidate 1. It wins on the brief itself — the highest
protein (~40g: tuna ~26g + Greek yogurt ~10g + peas ~4g) in the
shortest time, from true pantry/fridge staples, with a surprising
twist (sweet microwaved peas and diced pickle folded through a
yogurt-not-mayo tuna mash) and a vivid creamy/tangy/crunchy texture
contrast, all in one bowl with no cooking beyond a pea warm-through.
Candidate 2 is vivid but lower-protein and kimchi/cottage cheese are
less universal; candidate 3 is sweet and pleasant but the lowest
protein and the most familiar yogurt-bowl angle.
"""

import os
from pathlib import Path

ENTRY = (
    "Fork-mash 120g drained tuna + 100g Greek yogurt + 80g microwaved peas, "
    "mustard, diced pickle & chili flakes; eat cold from bowl — creamy, "
    "tangy, crunchy, ~40g protein in 4 min."
)


def output_path() -> Path:
    """Return entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).

    Falls back to ./entry.txt when the output directory cannot be
    created or is not writable (e.g. running outside the sandbox).
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        probe = out_dir / ".write-probe"
        probe.touch()
        probe.unlink()
        return out_dir / "entry.txt"
    except OSError:
        return Path("./entry.txt")


def main() -> None:
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
