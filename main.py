#!/usr/bin/env python3
"""Write the donut recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
import os
import tempfile
from pathlib import Path

ENTRY = """Brown-Butter Vanilla Glazed Donuts (12)
500g bread flour, 240ml milk, 60g sugar, 7g instant yeast, 5g salt, 1 egg (50g), 60g soft butter, 1 tsp vanilla, 1/4 tsp nutmeg; 1.5L neutral oil.
1) Warm milk to 38°C; add sugar+yeast, rest 5 min till foamy (none: replace yeast).
2) Add flour, salt, egg, vanilla, nutmeg; mix shaggy, rest 10 min. Knead in butter gradually; knead 8-10 min till smooth/elastic, slightly tacky. Cover; rise 60-75 min till doubled.
3) Roll 13mm thick on floured surface. Cut 12 rings (8cm, 3cm holes); reroll scraps once after 10-min rest. On floured parchment, cover; proof 30-40 min till puffy, dent springs back slowly.
4) Heat 5cm oil in heavy pot to 175°C/350°F. Lift off parchment; fry 3-4 at a time 45-60 sec/side, deep golden, keep 170-180°C. Drain 2 min; holes 30 sec.
Glaze: brown 30g butter 3-4 min till amber/nutty; cool 2 min, whisk in 240g powdered sugar, 45ml milk, 1 tsp vanilla, pinch salt, honey-thick. Dip warm donuts once, drip, set 10 min. Eat today."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.replace(tmp, out_dir / "entry.txt")
        os.chmod(out_dir / "entry.txt", 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
