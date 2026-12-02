import importlib

import pytest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

LIBS = [
    "fastapi", "uvicorn", "sqlalchemy", "alembic", "pydantic", "psycopg",
    "sklearn", "joblib", "httpx", "jwt", "bcrypt", "cryptography.fernet", "dotenv",
]


@pytest.mark.parametrize("name", LIBS)
def test_import(name):
    importlib.import_module(name)


def test_tfidf_logreg_predice_clase_valida():
    textos = [
        "reunion de trabajo",
        "informe del proyecto",
        "oferta gratis ganaste",
        "premio gratis ya",
    ]
    clases = ["trabajo", "trabajo", "spam", "spam"]
    vec = TfidfVectorizer()
    modelo = LogisticRegression().fit(vec.fit_transform(textos), clases)
    assert modelo.predict(vec.transform(["premio gratis"]))[0] == "spam"
