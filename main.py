"""Write an original inspired-by perfume recipe to /output/entry.txt."""

from pathlib import Path

# Proportions were balanced so bitter coffee (4.5%) leads vanilla (3.5%):
# a dark gourmand, not a cafe drink or a sweet dessert.
ENTRY = """Midnight Counter (30 g, inspired-by, not a replica)
Weigh: perfumer's alcohol 25.20 g; black coffee CO2 extract 1.35 g; vanilla absolute 1.05 g; patchouli oil 0.60 g; cedarwood oil 0.60 g; jasmine absolute 0.45 g; orange blossom absolute 0.30 g; pear accord 0.30 g; pink pepper oil 0.15 g.
Why it works: bitter coffee leads and vanilla rounds it without turning it into dessert; pear and pink pepper sparkle briefly, the florals soften the edges, and patchouli with cedar keeps the dry-down dark.
Mix: add patchouli, cedar, vanilla and coffee to the alcohol and swirl; add jasmine, orange blossom and pear, then pink pepper last. Cap and shake 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily for the first week; rest and cure 14 more days, then decant or filter if cloudy.
Patch test: dab a little on the inner elbow and wait 24-48 hours; do not use if red or itchy. Keep from eyes, broken skin, children and flames."""


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
