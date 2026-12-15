"""Limpieza de texto de correos antes de vectorizar (SPEC §3.2)."""

import html
import re
import unicodedata

from app.ml.stopwords_es import STOPWORDS

_TAGS = re.compile(r"<[^>]*>")
_URLS = re.compile(r"(?:https?://|www\.)\S+")
_EMAILS = re.compile(r"\S+@\S+")
_NON_LETTERS = re.compile(r"[^a-z]+")


def preprocess_text(text: str) -> str:
    text = html.unescape(_TAGS.sub(" ", text)).lower()
    text = _EMAILS.sub(" ", _URLS.sub(" ", text))
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = _NON_LETTERS.sub(" ", text).split()
    return " ".join(w for w in words if w not in STOPWORDS)
