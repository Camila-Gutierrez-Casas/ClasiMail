from app.ml.categories import CATEGORIES

CREDS = {"full_name": "Eva Prueba", "email": "eva.prueba@example.com", "password": "clave-segura-1"}


def test_categories_with_token(api_client):
    assert api_client.post("/api/v1/auth/register", json=CREDS).status_code == 201
    token = api_client.post("/api/v1/auth/login", json=CREDS).json()["access_token"]
    r = api_client.get("/api/v1/categories", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json() == list(CATEGORIES)


def test_categories_without_token(api_client):
    assert api_client.get("/api/v1/categories").status_code == 401
