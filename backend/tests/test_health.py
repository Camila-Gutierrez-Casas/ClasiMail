ALLOWED = "http://localhost:5173"
EVIL = "http://evil.example"


def preflight(client, origin):
    return client.options(
        "/api/v1/health",
        headers={"Origin": origin, "Access-Control-Request-Method": "GET"},
    )


def test_health(client):
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_cors_preflight_origen_permitido(client):
    assert preflight(client, ALLOWED).headers["access-control-allow-origin"] == ALLOWED


def test_cors_preflight_origen_no_permitido(client):
    assert "access-control-allow-origin" not in preflight(client, EVIL).headers


def test_cors_get_origen_permitido(client):
    r = client.get("/api/v1/health", headers={"Origin": ALLOWED})
    assert r.headers["access-control-allow-origin"] == ALLOWED
