import json
import re
from pathlib import Path

import pytest

from app.ml.categories import CATEGORIES
from app.ml.classifier import Classifier, apply_threshold

MINI = Path(__file__).parent / "fixtures" / "mini_dataset.csv"


@pytest.fixture(scope="module")
def trained(tmp_path_factory):
    clf = Classifier(tmp_path_factory.mktemp("artifacts"), MINI)
    clf.ensure_model_artifacts()
    return clf


def test_classify_email_returns_valid_category_and_confidence(trained):
    category, confidence = trained.classify_email("Cita medica", "laboratorio del doctor")
    assert category in CATEGORIES
    assert 0 <= confidence <= 1


def test_clear_text_passes_threshold(trained):
    # Vigila que las probabilidades no salgan tan planas que todo acabe en "otros".
    category, confidence = trained.classify_email("Cita medica", "laboratorio del doctor")
    assert category == "salud"
    assert confidence >= 0.30


def test_apply_threshold():
    assert apply_threshold("salud", 0.29) == "otros"
    assert apply_threshold("salud", 0.30) == "salud"


def test_ensure_creates_artifacts_with_metrics(trained):
    for name in ("model.joblib", "vectorizer.joblib", "metrics.json"):
        assert (trained.artifacts_dir / name).exists()
    metrics = json.loads((trained.artifacts_dir / "metrics.json").read_text(encoding="utf-8"))
    assert "accuracy" in metrics
    assert re.fullmatch(r"\d{8}T\d{6}", trained.model_version)


def test_ensure_does_not_retrain_when_artifacts_exist(trained, monkeypatch):
    def fail():
        raise AssertionError("no debe reentrenar")

    other = Classifier(trained.artifacts_dir, MINI)
    monkeypatch.setattr(other, "train", fail)
    other.ensure_model_artifacts()
    assert other.model_version == trained.model_version
