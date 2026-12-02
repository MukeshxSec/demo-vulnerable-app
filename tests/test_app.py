import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_index_lists_demo_endpoints(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "GET /health" in response.get_json()["endpoints"]


def test_health_returns_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_login_requires_credentials(client):
    response = client.post("/login", json={})

    assert response.status_code == 400
    assert response.get_json() == {"error": "username is required"}


def test_login_does_not_claim_to_authenticate(client):
    response = client.post(
        "/login",
        json={"username": "demo-user", "password": "not-a-real-password"},
    )

    assert response.status_code == 501
    assert response.get_json()["authenticated"] is False
    assert "not-a-real-password" not in response.get_data(as_text=True)


def test_search_returns_query_without_database_access(client):
    response = client.get("/search", query_string={"q": "demo query"})

    assert response.status_code == 200
    assert response.get_json() == {"query": "demo query", "results": []}
