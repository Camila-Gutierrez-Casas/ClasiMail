from cryptography.fernet import Fernet, InvalidToken

from app.config import settings


def _fernet() -> Fernet:
    try:
        return Fernet(settings.TOKEN_ENCRYPTION_KEY)
    except (ValueError, TypeError):
        # from None: la excepción original podría contener la clave.
        raise RuntimeError(
            "TOKEN_ENCRYPTION_KEY no está definida o no es una clave Fernet válida"
        ) from None


def encrypt(plain: str) -> str:
    return _fernet().encrypt(plain.encode()).decode()


def decrypt(token: str) -> str:
    try:
        return _fernet().decrypt(token.encode()).decode()
    except InvalidToken:
        raise RuntimeError("El token cifrado está corrupto o se cifró con otra clave") from None
