"""Clasificador de correos: TF-IDF + regresión logística (SPEC §3.2)."""

import csv
import json
from datetime import UTC, datetime
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from app.ml.categories import CATEGORIES
from app.ml.preprocess import preprocess_text

ARTIFACTS_DIR = Path(__file__).resolve().parent / "artifacts"
DATASET_PATH = Path(__file__).resolve().parents[2] / "data" / "base_dataset.csv"
MIN_CONFIDENCE = 0.30


def apply_threshold(category: str, confidence: float) -> str:
    return category if confidence >= MIN_CONFIDENCE else "otros"


class Classifier:
    def __init__(self, artifacts_dir: Path = ARTIFACTS_DIR, dataset_path: Path = DATASET_PATH):
        self.artifacts_dir = artifacts_dir
        self.dataset_path = dataset_path
        self.model = None
        self.vectorizer = None
        self.model_version: str | None = None

    def _paths(self) -> tuple[Path, Path, Path]:
        d = self.artifacts_dir
        return d / "model.joblib", d / "vectorizer.joblib", d / "metrics.json"

    def train(self) -> dict:
        with self.dataset_path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        texts = [preprocess_text(f"{r['subject']} {r['body']}") for r in rows]
        labels = [r["category"] for r in rows]
        x_tr, x_te, y_tr, y_te = train_test_split(
            texts, labels, test_size=0.2, stratify=labels, random_state=42
        )
        vectorizer = TfidfVectorizer()
        # C=20: con C=1 las probabilidades salen tan planas que casi todo cae bajo el umbral 0.30.
        model = LogisticRegression(C=20, max_iter=1000).fit(vectorizer.fit_transform(x_tr), y_tr)
        y_pred = model.predict(vectorizer.transform(x_te))
        report = classification_report(y_te, y_pred, output_dict=True, zero_division=0)
        now = datetime.now(UTC)
        metrics = {
            "model_version": now.strftime("%Y%m%dT%H%M%S"),
            "trained_at": now.isoformat(),
            "samples": {c: labels.count(c) for c in CATEGORIES},
            "accuracy": report["accuracy"],
            "precision": report["macro avg"]["precision"],
            "recall": report["macro avg"]["recall"],
            "f1": report["macro avg"]["f1-score"],
            "per_category": {c: report[c] for c in CATEGORIES if c in report},
            "labels": list(CATEGORIES),
            "confusion_matrix": confusion_matrix(y_te, y_pred, labels=list(CATEGORIES)).tolist(),
        }
        model_path, vec_path, metrics_path = self._paths()
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, model_path)
        joblib.dump(vectorizer, vec_path)
        metrics_path.write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
        self.model, self.vectorizer = model, vectorizer
        self.model_version = metrics["model_version"]
        return metrics

    def load_model_and_vectorizer(self) -> None:
        model_path, vec_path, metrics_path = self._paths()
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vec_path)
        self.model_version = json.loads(metrics_path.read_text(encoding="utf-8"))["model_version"]

    def ensure_model_artifacts(self) -> None:
        if all(p.exists() for p in self._paths()):
            self.load_model_and_vectorizer()
        else:
            self.train()

    def classify_email(self, subject: str, body: str) -> tuple[str, float]:
        x = self.vectorizer.transform([preprocess_text(f"{subject} {body}")])
        proba = self.model.predict_proba(x)[0]
        i = proba.argmax()
        return apply_threshold(str(self.model.classes_[i]), float(proba[i])), float(proba[i])
