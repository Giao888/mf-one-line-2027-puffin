"""One Line, 2027 — a make.fun entry.

One bold sentence, at most 200 characters, predicting Bitcoin, gold
or AI in 2027. The judge weighs boldness first, then wit, then punch,
so the line makes three specific calls at once instead of hedging
on a single one. Writes the line to entry.txt.
"""
import os

CAP = 200

# The three calls, kept as separate clauses so each stays checkable:
# a Bitcoin price, a gold verdict, and an AI jobs prediction.
CLAUSES = [
    "By December 2027 Bitcoin trades above $120,000",
    "gold is the trade nobody brags about",
    "an AI agent holds a paying job — with a performance review.",
]


def build_line():
    """Assemble the single sentence from its three clauses."""
    line = ", ".join(CLAUSES[:2]) + ", and " + CLAUSES[2]
    return line


def check_cap(line):
    """The gate: the whole entry is one line of at most CAP characters."""
    if not line or not line.strip():
        raise SystemExit("the line is empty")
    if len(line) > CAP:
        raise SystemExit(f"line breaks the cap: {len(line)} chars > {CAP}")
    if "\n" in line:
        raise SystemExit("the entry must be a single line")
    if "2027" not in line:
        raise SystemExit("the prediction has to name its year")


def main():
    line = build_line()
    check_cap(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
