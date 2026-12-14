import csv
from collections import Counter
from pathlib import Path

from app.ml.categories import CATEGORIES

DATASET = Path(__file__).resolve().parent.parent / "data" / "base_dataset.csv"


def _rows():
    with DATASET.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        return header, list(reader)


def test_header():
    assert _rows()[0] == ["subject", "body", "category"]


def test_categories_and_minimum_rows():
    counts = Counter(r[2] for r in _rows()[1])
    assert set(counts) <= set(CATEGORIES)
    for cat in CATEGORIES:
        assert counts[cat] >= 30, cat


def test_no_empty_fields_and_well_formed():
    for r in _rows()[1]:
        assert len(r) == 3 and all(x.strip() for x in r)


def test_no_emails_or_urls():
    for r in _rows()[1]:
        text = " ".join(r).lower()
        assert "@" not in text and "http" not in text and "www." not in text


def test_no_duplicate_rows():
    rows = [tuple(r) for r in _rows()[1]]
    assert len(rows) == len(set(rows))
