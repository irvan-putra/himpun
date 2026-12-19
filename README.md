# himpun

Himpun ("gather") - a broad general-knowledge wiki, gathered in one place.

**All content in this wiki is AI-generated (Fenrir, qwen/qwen3.8-27b) and
unverified.** It may be wrong, incomplete or out of date. Do not rely on it
for anything important; check primary sources. Every page names the model
that wrote it and, where possible, its sources.

Live wiki: https://vanipy.com/himpun/

## Contents (November 26, 2026)

418 articles across 16 categories: Animals (9), Arts (23), Computing (71),
Earth (42), Everyday (25), Fiction (16), Food (11), Geography (11), Health (7),
History (31), Indonesia (44), Mathematics (13), Restart Civilization (26),
Science (47), Society (9), Space (12), Sports (8), Technology (13).
The Fiction category holds the Splinterwake serial (8 chapters, 3 character
pages, 3 faction pages, world rules, series guide) - all invented.
Every article passed a second AI review-and-expand pass for 50 of the 181
wave-2 articles so far; the rest are first-pass drafts.

## Checks

`npm run check` runs every check, in the order `tools/check_groups.json` lists them:

- **python** - `types`, `test`: `tools/*.py` and `tests/` under pyright, then the tests under coverage, which fails below 100%.
- **page** - `titles`, `size`, `links`: every page has a title; each page is measured raw and gzip against its own budget in `tools/size_budget.json`; every local link and fragment resolves, with external links counted and left alone.

Python tools come from `requirements-dev.txt`. CI runs the two groups as two jobs in **Code checks**.
