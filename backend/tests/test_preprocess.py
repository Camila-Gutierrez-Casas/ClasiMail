from pathlib import Path

import pytest

import app.ml.preprocess as preprocess_module
from app.ml.preprocess import preprocess_text


def test_lowercase():
    assert preprocess_text("REUNION Importante") == "reunion importante"


def test_html_removed():
    assert preprocess_text("<p>Hola <b>equipo</b></p>&nbsp;factura") == "hola equipo factura"


def test_urls_removed():
    out = preprocess_text("mira https://ejemplo.com/a?b=1 y www.sitio.org ahora")
    assert out == "mira ahora"


def test_emails_removed():
    assert preprocess_text("escribe a juan.perez@correo.com factura") == "escribe factura"


def test_numbers_and_punctuation_removed():
    assert preprocess_text("Pago #123: $4.500, vence 2026!") == "pago vence"


def test_accents_removed():
    assert preprocess_text("canción médica") == "cancion medica"


def test_stopwords_removed():
    assert preprocess_text("el informe de la reunion") == "informe reunion"


@pytest.mark.parametrize("text", ["", "   ", "\n\t", "!!! ??? 123", "<br>", "de la el"])
def test_empty_like_returns_empty(text):
    assert preprocess_text(text) == ""


@pytest.mark.parametrize(
    "text",
    [
        "<p>Hola, visita http://x.com o escribe a a@b.co</p>",
        "Reunión URGENTE mañana a las 10:00!!",
        "Cita médica: 12/05/2026 &amp; resultados",
        "Más información en www.universidad.edu.co",
    ],
)
def test_idempotent(text):
    once = preprocess_text(text)
    assert preprocess_text(once) == once


def test_no_nltk():
    src = Path(preprocess_module.__file__).read_text(encoding="utf-8")
    assert "nltk" not in src
