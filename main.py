"""Tiny entry: write a single-line recipe note to entry.txt."""
import os

LINE = (
    "Mash a 120g tin of sardines with 150g silken tofu, chili crisp, "
    "lemon and cucumber: 32g protein in 4 minutes, creamy, fiery, "
    "still tasting like the sea.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Ensure entry length is within expected bounds
    assert 1 <= len(LINE) <= 180, "Entry length out of bounds"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()