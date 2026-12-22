import os

LINE = (
    "His fridge here: he'll commit \u2014 four open mustards, one lonely egg, "
    "and a mystery Tupperware from March he checks nightly but still won't label."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
