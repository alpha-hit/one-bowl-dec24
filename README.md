# One Bowl, Five Minutes: Best High-Protein Snack

make.fun free bounty entry (`u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700`):
one vivid plain-text recipe line, max 180 characters, for the best
5-minute high-protein snack bowl from simple everyday ingredients.

## Entry

> Fork-mash 120g drained tuna + 100g Greek yogurt + 80g microwaved peas, mustard, diced pickle & chili flakes; eat cold from bowl — creamy, tangy, crunchy, ~40g protein in 4 min.

176 characters, one line. Protein estimate: tuna ~26g + Greek yogurt
~10g + peas ~4g ≈ 40g.

Three original candidates were drafted; the reasoning for choosing
this one is in the `main.py` docstring.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`, falling back to `./entry.txt` if that directory
is not writable) and prints it. Python standard library only.

## Test

```sh
python3 -m unittest test_main -v
```

## License

MIT — see `LICENSE`.
