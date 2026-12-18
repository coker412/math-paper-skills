"""Check the example links, paired passages and subset counts."""
from itertools import product
from math import comb
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
pairs = root / "math-paper-writing/references/profile-applications.md"
for page in (root / "README.md", root / "README.en.md", root / "examples/README.md", pairs):
    for link in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding="utf-8")):
        if not link.startswith(("https://", "http://", "#")):
            assert (page.parent / link.split("#")[0]).exists(), (page, link)
sections = pairs.read_text(encoding="utf-8").split("\n## ")[1:]
assert len(sections) == 2
for section in sections:
    assert section.index("**Before**") < section.index("**After**")
for n in range(11):
    counts = [0] * (n + 1)
    for subset in product((0, 1), repeat=n):
        counts[sum(subset)] += 1
    assert counts == [comb(n, k) for k in range(n + 1)]
print("Example links, paired passages and subset counts for n=0..10 passed.")
