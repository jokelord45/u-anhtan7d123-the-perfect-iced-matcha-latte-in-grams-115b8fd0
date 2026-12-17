"""The Perfect Iced Matcha Latte in Grams (make.fun entry).

Writes one short recipe (gate: 1-500 UTF-8 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

# Ratios: 4g matcha whisked in 50g water is strong enough to survive
# 180g milk and 120g ice melt; 10g honey sweetens without masking it.
ENTRY = (
    "Whisk 4g ceremonial matcha with 50g water at 75°C in a W motion "
    "until foamy and clump-free. Stir in 10g honey while warm. Fill a "
    "glass with 120g ice, add 180g cold milk, then slowly layer the "
    "matcha over the back of a spoon. Tip: use 75°C water, never "
    "boiling—hotter water makes ceremonial matcha bitter and dulls "
    "its green."
)
MAX_CHARS = 500


def validate(entry: str) -> None:
    """Check the gate and every brief requirement before writing."""
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    # Gram quantities for all four required ingredients.
    for required in ("4g ceremonial matcha", "50g water",
                     "180g cold milk", "10g honey"):
        assert required in entry, f"missing {required}"
    # Whisking step, layering step, and one temperature tip.
    assert "Whisk" in entry and "layer" in entry
    assert "Tip:" in entry and "75°C" in entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
