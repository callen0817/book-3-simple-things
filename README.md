# 3 Simple Things

### Peace, Healing, and Discernment: The Three Greatest Prayers

**By Christopher M. Allen**

> *Perfection is not the prerequisite for happiness. We do not need a world in which nothing goes wrong. We need the ability to enjoy what is right, recover from what goes wrong, and develop enough wisdom to prevent ourselves from unnecessarily destroying either.*

---

## About the Book

What if the three greatest things you could ask God for were not things at all, but the conditions that make everything else worth having?

*3 Simple Things* explores the personal philosophical premise that the three greatest prayers—or three wisest wishes—a human being could ever make are:

- **Peace** (*God the Son*) — the ability to enjoy the life you have been given without depriving another being of the same opportunity.
- **Healing** (*God the Holy Spirit*) — the capacity to recover, adapt, forgive, and rediscover peace after the inevitable disruptions of life.
- **Discernment** (*God the Father*) — the wisdom to recognize cause and effect, distinguish what is right from what is merely desirable, and make decisions that establish, restore, and preserve peace and healing.

Structured in **6 parts and 24 chapters** (~42,000+ words / ~185–190 printed pages in a 5.5 × 8.5 in. hardcover format), the manuscript weaves together philosophy, Christian symbolism, personal reflection, behavioral psychology, and everyday human experience.

---

## Repository Structure

```text
.
├── 3-Simple-Things-Full-Manuscript.md   # Complete compiled manuscript
├── manuscript/
│   ├── 00-front-matter.md               # Title page, epigraph, TOC, Preface
│   ├── part-1-three-wishes/             # Chapters 1–3
│   ├── part-2-peace/                    # Chapters 4–8
│   ├── part-3-healing/                  # Chapters 9–13
│   ├── part-4-discernment/              # Chapters 14–18
│   ├── part-5-the-trinity/              # Chapters 19–22
│   ├── part-6-the-final-prayer/         # Chapters 23–24
│   └── 99-back-matter.md                # The Trinity Prayer, Appendix, Collection
└── scripts/
    └── build_manuscript.py              # Compiles chapters and reports word/page counts
```

## Compiling the Manuscript

Run the build script after editing any individual chapter to regenerate `3-Simple-Things-Full-Manuscript.md` and inspect updated word and page counts:

```bash
python3 scripts/build_manuscript.py
```
