"""One-line make.fun entry: DIY Madam Moiselle perfume recipe."""

ENTRY = "Mix 30ml alcohol with 3 drops top: orange, mandarin, bergamot, orange blossom; 2 heart: Turkish rose, jasmine, ylang ylang, mimosa; 1 base: patchouli, vanilla, vetiver, tonka, opoponax, white musk. Macerate 4 wks, shake daily, filter. Patch-test first; never use oils undiluted."

assert 1 <= len(ENTRY) <= 280, f"ENTRY is {len(ENTRY)} chars"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
