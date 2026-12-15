from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from urllib.parse import urlencode

import httpx
import jwt

from app.config import settings
from app.security import ALGORITHM, _secret

SCOPES = "Mail.Read User.Read offline_access"
GRAPH_ME_URL = "https://graph.microsoft.com/v1.0/me"
STATE_PURPOSE = "ms_oauth"
STATE_MINUTES = 10


class GraphError(Exception):
    """Fallo al hablar con Microsoft. El mensaje nunca incluye tokens ni secretos."""


@dataclass
class TokenSet:
    access_token: str
    refresh_token: str
    expires_at: datetime  # UTC


def create_state(user_id: int) -> str:
    claims = {
        "sub": str(user_id),
        "aud": STATE_PURPOSE,  # con aud, decode_access_token (login) rechaza el state
        "exp": datetime.now(UTC) + timedelta(minutes=STATE_MINUTES),
    }
    return jwt.encode(claims, _secret(), algorithm=ALGORITHM)


def read_state(state: str) -> int:
    """Devuelve el user_id. Lanza jwt.InvalidTokenError si no es un state válido."""
    claims = jwt.decode(
        state,
        _secret(),
        algorithms=[ALGORITHM],
        audience=STATE_PURPOSE,
        options={"require": ["exp", "sub"]},
    )
    return int(claims["sub"])


class MicrosoftGraphService:
    def __init__(self, client: httpx.Client | None = None):
        self.client = client or httpx.Client(timeout=10)
        base = f"https://login.microsoftonline.com/{settings.MS_TENANT}/oauth2/v2.0"
        self.authorize_url = f"{base}/authorize"
        self.token_url = f"{base}/token"

    def build_authorization_url(self, user_id: int) -> str:
        query = urlencode(
            {
                "client_id": settings.MS_CLIENT_ID,
                "response_type": "code",
                "redirect_uri": settings.MS_REDIRECT_URI,
                "response_mode": "query",
                "scope": SCOPES,
                "state": create_state(user_id),
                "prompt": "select_account",
            }
        )
        return f"{self.authorize_url}?{query}"

    def exchange_code(self, code: str) -> TokenSet:
        return self._token_request(
            {
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": settings.MS_REDIRECT_URI,
            }
        )

    def refresh_token(self, refresh_token: str) -> TokenSet:
        return self._token_request({"grant_type": "refresh_token", "refresh_token": refresh_token})

    def get_me(self, access_token: str) -> str:
        data = self._send("GET", GRAPH_ME_URL, headers={"Authorization": f"Bearer {access_token}"})
        email = data.get("mail") or data.get("userPrincipalName")
        if not email:
            raise GraphError("Microsoft no devolvió el correo de la cuenta")
        return email.lower()

    def _token_request(self, form: dict) -> TokenSet:
        form = {
            **form,
            "client_id": settings.MS_CLIENT_ID,
            "client_secret": settings.MS_CLIENT_SECRET,
            "scope": SCOPES,
        }
        data = self._send("POST", self.token_url, data=form)
        # en un refresh Microsoft puede no rotar el refresh token: se conserva el anterior
        refresh = data.get("refresh_token") or form.get("refresh_token")
        try:
            if not refresh:
                raise KeyError("refresh_token")
            return TokenSet(
                access_token=data["access_token"],
                refresh_token=refresh,
                expires_at=datetime.now(UTC) + timedelta(seconds=int(data["expires_in"])),
            )
        except (KeyError, TypeError, ValueError):
            raise GraphError("Respuesta de token de Microsoft incompleta") from None

    def _send(self, method: str, url: str, **kwargs) -> dict:
        try:
            response = self.client.request(method, url, **kwargs)
            response.raise_for_status()
            data = response.json()
        except httpx.HTTPStatusError as exc:
            code = _error_code(exc.response)
            detail = f" ({code})" if code else ""
            raise GraphError(f"Microsoft respondió {exc.response.status_code}{detail}") from None
        except (httpx.HTTPError, ValueError) as exc:
            raise GraphError(f"No se pudo contactar a Microsoft: {type(exc).__name__}") from None
        if not isinstance(data, dict):
            raise GraphError("Respuesta inesperada de Microsoft")
        return data


def _error_code(response: httpx.Response) -> str | None:
    try:
        error = response.json().get("error")
    except (ValueError, AttributeError):
        return None
    return error if isinstance(error, str) else None
