"""Fail if a fact has no source or an unknown status."""
from pathlib import Path
import pandas as pd

raw = Path(__file__).resolve().parents[1] / "data" / "raw"
facts, sources = pd.read_csv(raw / "facts.csv"), pd.read_csv(raw / "sources.csv")
missing = set(facts.source_id) - set(sources.source_id)
assert not missing, f"Unknown sources: {missing}"
assert set(facts.status) <= {"official", "secondary", "conflicting"}, "Unknown status"
assert not facts.duplicated(["product_id", "attribute"]).any(), "Duplicate fact"
print(f"OK: {len(facts)} facts")
print(pd.crosstab(facts.product_id, facts.status))
