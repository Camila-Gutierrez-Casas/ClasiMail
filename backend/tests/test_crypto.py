import dataclasses

import pytest

from app.services import crypto


def test_ida_y_vuelta():
    assert crypto.decrypt(crypto.encrypt("secreto-123")) == "secreto-123"


def test_cifrado_no_contiene_texto_en_claro():
    assert "secreto-123" not in crypto.encrypt("secreto-123")


@pytest.mark.parametrize("bad_key", ["", "clave-invalida-xyz"])
def test_clave_invalida_no_filtra_la_clave(monkeypatch, bad_key):
    monkeypatch.setattr(
        crypto, "settings", dataclasses.replace(crypto.settings, TOKEN_ENCRYPTION_KEY=bad_key)
    )
    with pytest.raises(RuntimeError) as exc:
        crypto.encrypt("x")
    assert "TOKEN_ENCRYPTION_KEY" in str(exc.value)
    assert bad_key not in str(exc.value) or bad_key == ""
    assert exc.value.__cause__ is None and exc.value.__suppress_context__


def test_token_corrupto():
    with pytest.raises(RuntimeError, match="corrupto"):
        crypto.decrypt("no-es-un-token")
