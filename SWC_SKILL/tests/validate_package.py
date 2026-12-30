"""Validate package structure and synthetic benchmark schema; not model performance."""
import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
core = (root / "SKILL.md").read_text(encoding="utf-8")
front = core.split("---", 2)[1].strip().splitlines()
assert len(front) == 2 and front[0] == "name: swc-skill" and front[1].startswith("description: ")
for link in re.findall(r"\]\(([^)]+)\)", core):
    assert (root / link).is_file(), link
data = json.loads((root / "tests/benchmark.json").read_text(encoding="utf-8"))
cases = data["cases"]
assert data["status"] == "synthetic-development-only"
assert len(cases) == len({x["id"] for x in cases}) == 100
assert len({x["input"] for x in cases}) == 100
assert Counter(x["category"] for x in cases) == {
    "sentence_progression": 25, "paragraph_progression": 20,
    "concept_dependencies": 15, "argumentation": 15,
    "evidence_integrity": 15, "concision": 10,
}
assert all(x["input"] and x["expected"] and x["family"] and x["label"] for x in cases)
assert all("original" in x for x in cases if x["mode"] == "AUDIT_REVISION")
assert {"coherent_control", "defect"} <= {x["label"] for x in cases}
print("PASS: frontmatter, linked resources, 100 unique development cases and category counts.")
