from datetime import UTC, datetime, timedelta
from urllib.parse import parse_qs, urlparse

import httpx
import jwt
import pytest

from app.config import settings
from app.security import ALGORITHM, _secret, create_access_token, decode_access_token
from app.services.microsoft_graph import (
    GraphError,
    MicrosoftGraphService,
    create_state,
    read_state,
)


def service(handler) -> MicrosoftGraphService:
    return MicrosoftGraphService(httpx.Client(transport=httpx.MockTransport(handler)))


def test_authorization_url():
    url = urlparse(MicrosoftGraphService().build_authorization_url(7))
    q = {k: v[0] for k, v in parse_qs(url.query).items()}
    assert url.path == "/common/oauth2/v2.0/authorize"
    assert q["scope"] == "Mail.Read User.Read offline_access"
    assert q["client_id"] == settings.MS_CLIENT_ID
    assert q["redirect_uri"] == settings.MS_REDIRECT_URI
    assert q["prompt"] == "select_account"
    assert read_state(q["state"]) == 7


def test_state_rejected():
    expired = jwt.encode(
        {"sub": "1", "aud": "ms_oauth", "exp": datetime.now(UTC) - timedelta(minutes=1)},
        _secret(),
        algorithm=ALGORITHM,
    )
    for bad in (expired, create_state(1) + "x", create_access_token(1, "usuario")):
        with pytest.raises(jwt.InvalidTokenError):
            read_state(bad)


def test_state_is_not_a_login_token():
    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(create_state(1))


def test_exchange_code():
    seen = {}

    def handler(request):
        seen.update(parse_qs(request.content.decode()))
        return httpx.Response(
            200,
            json={"access_token": "A", "refresh_token": "R", "expires_in": 3600},
        )

    tokens = service(handler).exchange_code("the-code")
    assert seen["grant_type"] == ["authorization_code"]
    assert seen["code"] == ["the-code"]
    assert seen["client_secret"] == [settings.MS_CLIENT_SECRET]
    assert (tokens.access_token, tokens.refresh_token) == ("A", "R")
    assert abs(tokens.expires_at - (datetime.now(UTC) + timedelta(hours=1))) < timedelta(seconds=10)


def test_refresh_keeps_old_refresh_token_when_not_rotated():
    seen = {}

    def handler(request):
        seen.update(parse_qs(request.content.decode()))
        return httpx.Response(200, json={"access_token": "A2", "expires_in": 60})

    tokens = service(handler).refresh_token("old-R")
    assert seen["grant_type"] == ["refresh_token"]
    assert seen["client_secret"] == [settings.MS_CLIENT_SECRET]
    assert (tokens.access_token, tokens.refresh_token) == ("A2", "old-R")


def test_get_me():
    def make(body):
        def handler(request):
            assert request.headers["Authorization"] == "Bearer tok"
            return httpx.Response(200, json=body)

        return service(handler)

    me = make({"mail": "Ana@Outlook.com", "userPrincipalName": "x"}).get_me("tok")
    assert me == "ana@outlook.com"
    me = make({"mail": None, "userPrincipalName": "Ana@Hotmail.com"}).get_me("tok")
    assert me == "ana@hotmail.com"


def test_microsoft_400_becomes_graph_error_without_secrets():
    body = {"error": "invalid_grant", "error_description": "tok-123"}
    svc = service(lambda r: httpx.Response(400, json=body))
    with pytest.raises(GraphError) as exc:
        svc.refresh_token("secret-refresh")
    msg = str(exc.value)
    assert "400" in msg and "invalid_grant" in msg
    assert settings.MS_CLIENT_SECRET not in msg and "secret-refresh" not in msg


def test_network_error_becomes_graph_error():
    def handler(request):
        raise httpx.ConnectError("boom", request=request)

    with pytest.raises(GraphError) as exc:
        service(handler).get_me("tok")
    assert "ConnectError" in str(exc.value)
