"""One Line, 2027 — a make.fun entry.

One bold sentence, at most 200 characters, predicting Bitcoin, gold
or AI in 2027. Writes the line to entry.txt.

The judge weighs boldness first, then wit, then punch — so the line
makes three specific calls at once instead of hedging on one.
"""
import os

TEXT = "By December 2027 Bitcoin trades above $120,000, gold is the trade nobody brags about, and an AI agent holds a paying job — with a performance review."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
