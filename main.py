"""Write one original Libre-inspired kitchen perfume recipe to entry.txt."""

import os

ENTRY = """Libre-inspired kitchen perfume: one 30.0g bottle (original blend)
Need: 0.01g scale, dark spray bottle, small funnel.
Top: mandarin oil 1.2g, lavender oil 0.9g, petitgrain oil 0.6g, blackcurrant absolute 0.3g.
Heart: orange blossom absolute 1.2g, jasmine absolute 0.6g.
Base: vanilla oil 0.9g, synthetic musk oil 0.9g, cedarwood oil 0.6g, ambergris accord 0.3g.
Carrier: perfumer's alcohol 22.5g. Total 30.0g, 25% fragrance.
Mix: alcohol in bottle first; add base, heart, then top, weighing each straight in. Cap, swirl gently 1 minute.
Macerate 14 days in a cool dark cupboard, swirling daily for week one; it rounds and softens.
Patch test: dab inside elbow, wait 24 hours; skip wearing if skin reddens or itches. Keep from flames and eyes.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
