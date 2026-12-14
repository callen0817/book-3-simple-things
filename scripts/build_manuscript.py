#!/usr/bin/env python3
"""Compile all manuscript sections of '3 Simple Things' into a single book file and report metrics."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = ROOT / "manuscript"
OUTPUT_FILE = ROOT / "3-Simple-Things-Full-Manuscript.md"

ORDERED_FILES = [
    "00-front-matter.md",
    "part-1-three-wishes/chapter-01-if-you-had-three-wishes.md",
    "part-1-three-wishes/chapter-02-the-problem-with-getting-everything-you-want.md",
    "part-1-three-wishes/chapter-03-the-purpose-of-being-here.md",
    "part-2-peace/chapter-04-peace-is-not-silence.md",
    "part-2-peace/chapter-05-the-right-to-enjoy-existing.md",
    "part-2-peace/chapter-06-happiness-without-permission.md",
    "part-2-peace/chapter-07-the-prince-of-peace.md",
    "part-2-peace/chapter-08-the-impermanence-of-peace.md",
    "part-3-healing/chapter-09-everything-eventually-breaks.md",
    "part-3-healing/chapter-10-the-many-forms-of-healing.md",
    "part-3-healing/chapter-11-forgiveness-is-a-form-of-freedom.md",
    "part-3-healing/chapter-12-when-healing-does-not-mean-returning.md",
    "part-3-healing/chapter-13-the-spirit-that-restores.md",
    "part-4-discernment/chapter-14-a-world-governed-by-cause-and-effect.md",
    "part-4-discernment/chapter-15-intelligence-is-not-wisdom.md",
    "part-4-discernment/chapter-16-the-gift-of-knowing-what-matters.md",
    "part-4-discernment/chapter-17-the-father-who-knows-all.md",
    "part-4-discernment/chapter-18-knowing-when-to-fight-and-when-to-let-go.md",
    "part-5-the-trinity/chapter-19-why-three-are-greater-than-one.md",
    "part-5-the-trinity/chapter-20-the-selfless-wishes.md",
    "part-5-the-trinity/chapter-21-a-world-that-made-the-same-wish.md",
    "part-5-the-trinity/chapter-22-the-things-we-would-no-longer-need-to-wish-for.md",
    "part-6-the-final-prayer/chapter-23-what-if-god-already-granted-them.md",
    "part-6-the-final-prayer/chapter-24-if-i-only-had-three-wishes.md",
    "99-back-matter.md",
]


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w']+\b", text))


def main() -> None:
    sections: list[str] = []
    total_words = 0
    missing: list[str] = []

    print(f"{'File':<68} {'Words':>7} {'Est. Pages':>10}")
    print("-" * 88)

    for rel_path in ORDERED_FILES:
        file_path = MANUSCRIPT_DIR / rel_path
        if not file_path.exists():
            missing.append(rel_path)
            continue
        content = file_path.read_text(encoding="utf-8").strip()
        words = count_words(content)
        pages = words / 225.0
        total_words += words
        print(f"{rel_path:<68} {words:>7,} {pages:>10.1f}")
        sections.append(content)

    print("-" * 88)
    print(f"{'TOTAL':<68} {total_words:>7,} {total_words / 225.0:>10.1f}")

    if missing:
        print("\nMISSING FILES:")
        for m in missing:
            print(f"  - {m}")
        raise SystemExit(1)

    compiled = "\n\n---\n\n".join(sections) + "\n"
    OUTPUT_FILE.write_text(compiled, encoding="utf-8")
    print(f"\nCompiled full manuscript -> {OUTPUT_FILE} ({total_words:,} words, ~{round(total_words / 225)} printed pages at 5.5x8.5 in.)")


if __name__ == "__main__":
    main()
