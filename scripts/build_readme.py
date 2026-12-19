#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Normalise README.md and recompute its counts.

Reads README.md, renumbers the rows of the reference table, and refreshes every
count: the header badges, the teaser caption, the intro sentence, and the
Statistics table. Link labels in the reference table must be DOI, arXiv, or
Paper; the script checks each row has a well-formed link and reports totals.

The file is rewritten in place and the transformation is idempotent -- running
it on its own output is a no-op. METHODOLOGY.md is maintained by hand and is
deliberately left alone.

Usage:  python scripts/build_readme.py
"""

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
FIGURES = os.path.join(ROOT, "figures")

TABLE_HDR = "| # | Key | Title | First author | Venue / Year | Link |"
ROW = re.compile(r"^\|\s*(?P<idx>\d+)\s*\|\s*`(?P<key>[^`]+)`\s*\|")
LINK = re.compile(r"\[(?P<label>DOI|arXiv|Paper)\]\((?P<url>https?://[^)]+)\)")


def fail(message):
    sys.exit("README.md: %s" % message)


text = io.open(README, encoding="utf-8").read()
lines = text.splitlines()

if TABLE_HDR not in lines:
    fail("reference table header not found")
i_hdr = lines.index(TABLE_HDR)
i_sep = i_hdr + 1
if i_sep >= len(lines) or not re.match(r"^\|\s*-+", lines[i_sep]):
    fail("reference table separator not found")

i_end = i_sep + 1
rows = []
while i_end < len(lines) and ROW.match(lines[i_end]):
    rows.append(lines[i_end])
    i_end += 1
if not rows:
    fail("reference table has no rows")

new_rows = []
doi = arxiv = paper = 0
for idx, row in enumerate(rows, 1):
    match = ROW.match(row)
    if not match:
        fail("unparsable reference row: %s" % row)
    link = LINK.search(row)
    if not link:
        fail("row %d has no DOI/arXiv/Paper link: %s" % (idx, row))
    label, url = link.group("label"), link.group("url")
    if label == "DOI":
        doi += 1
        if "doi.org/" not in url:
            fail("row %d: DOI label with non-DOI URL: %s" % (idx, url))
    elif label == "arXiv":
        arxiv += 1
        if "arxiv.org/" not in url:
            fail("row %d: arXiv label with non-arXiv URL: %s" % (idx, url))
    else:
        paper += 1
    new_rows.append(ROW.sub("| %d | `%s` |" % (idx, match.group("key")),
                            row, count=1))

lines[i_sep + 1:i_end] = new_rows

figures = len([f for f in os.listdir(FIGURES) if f.lower().endswith(".pdf")])
refs = len(new_rows)
if doi + arxiv + paper != refs:
    fail("link counts do not add up")

out = "\n".join(lines)

stats = {
    "References indexed": refs,
    "Figures": figures,
    "With DOI links": doi,
    "With arXiv links": arxiv,
    "Other publisher links": paper,
}
for label, value in stats.items():
    out = re.sub(
        r"(?m)^\| " + re.escape(label) + r" \| [^|]*\|$",
        "| %s | %d |" % (label, value),
        out,
    )

out = re.sub(r"References-\d+", "References-%d" % refs, out)
out = re.sub(r"Figures-\d+", "Figures-%d" % figures, out)
out = re.sub(
    r"(Distribution of the )\d+( bibliographic entries)",
    lambda m: "%s%d%s" % (m.group(1), refs, m.group(2)),
    out,
)
out = re.sub(
    r"(indexes all \*\*)\d+( references\*\*)",
    lambda m: "%s%d%s" % (m.group(1), refs, m.group(2)),
    out,
)

out = "\n".join(out.splitlines()) + "\n"
if out != text:
    io.open(README, "w", encoding="utf-8", newline="\n").write(out)
    print("README.md updated")
else:
    print("README.md already up to date")

print("ok refs=%d figures=%d doi=%d arxiv=%d paper=%d"
      % (refs, figures, doi, arxiv, paper))
