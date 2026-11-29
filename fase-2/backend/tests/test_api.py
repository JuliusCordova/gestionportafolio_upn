"""Security-first API tests; all identities and project data are synthetic."""
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from ayniq_api.api import create_app
from ayniq_api.domain import (
    InMemoryPrincipalRepository, InMemoryProjectRepository,
    Principal, Project,
)


class StubVerifier:
    def verify(self, token: str) -> str:
        if token == "valid-a":
            return "https://accounts.google.com|user-a"
        if token == "valid-b":
            return "https://accounts.google.com|user-b"
        if token == "no-permission":
            return "https://accounts.google.com|user-c"
        if token == "disabled-user":
            return "https://accounts.google.com|user-d"
        raise HTTPException(status_code=401, detail="Invalid identity token")


@pytest.fixture
def client():
    projects = InMemoryProjectRepository((
        Project("p-001", "Proyecto alfa DEMO", "DRAFT", "pm-a", "sponsor-a", None, 1),
        Project("p-002", "Proyecto beta DEMO", "IN_PROGRESS", "pm-b", "sponsor-b", 65, 3),
    ))
    principals = InMemoryPrincipalRepository((
        Principal("https://accounts.google.com|user-a", frozenset({"project:read"}), frozenset({"p-001"})),
        Principal("https://accounts.google.com|user-b", frozenset({"project:read"}), frozenset({"p-002"})),
        Principal("https://accounts.google.com|user-c", frozenset(), frozenset({"p-001"})),
        Principal("https://accounts.google.com|user-d", frozenset({"project:read"}), frozenset({"p-001"}), False),
    ))
    return TestClient(create_app(projects, principals, StubVerifier()))


def headers(token="valid-a"):
    return {"Authorization": f"Bearer {token}"}


def test_health_is_safe_without_auth(client):
    assert client.get("/health").json() == {"status": "ok", "service": "ayniq-api"}


@pytest.mark.parametrize("header", [{}, {"X-ATLAS-USER": "admin", "X-ATLAS-ROLES": "platform_admin"},
    {"Authorization": "Basic admin:admin"}, headers("invalid")])
def test_missing_or_unverified_identity_rejected(client, header):
    assert client.get("/api/v1/projects", headers=header).status_code == 401


def test_me_returns_only_verified_subject(client):
    response = client.get("/api/v1/me", headers=headers())
    assert response.status_code == 200
    assert response.json() == {
        "user_id": "https://accounts.google.com|user-a",
        "permissions": ["project:read"],
        "project_scopes": ["p-001"],
    }


def test_list_is_scoped_before_serialization(client):
    response = client.get("/api/v1/projects", headers=headers())
    assert response.status_code == 200
    assert [p["project_id"] for p in response.json()["items"]] == ["p-001"]
    assert "Proyecto beta" not in response.text


def test_deep_link_cross_project_hidden(client):
    response = client.get("/api/v1/projects/p-002", headers=headers())
    assert response.status_code == 404
    assert "beta" not in response.text.lower()


def test_no_permission_and_disabled_account(client):
    assert client.get("/api/v1/projects", headers=headers("no-permission")).status_code == 403
    assert client.get("/api/v1/projects", headers=headers("disabled-user")).status_code == 403


def test_real_project_and_reported_progress_not_inferred(client):
    first = client.get("/api/v1/projects/p-001", headers=headers()).json()
    assert first["progress_reported_pct"] is None
    second = client.get("/api/v1/projects/p-002", headers=headers("valid-b")).json()
    assert second["progress_reported_pct"] == 65


def test_query_does_not_override_actor_scope(client):
    response = client.get("/api/v1/projects?user_id=user-b", headers=headers())
    assert response.status_code == 200
    assert [p["project_id"] for p in response.json()["items"]] == ["p-001"]


@pytest.mark.parametrize("limit", [0, -1, 101])
def test_invalid_limit_rejected(client, limit):
    assert client.get(f"/api/v1/projects?limit={limit}", headers=headers()).status_code == 422


def test_no_business_writes_exist(client):
    for path in ["/api/v1/projects", "/demo/reset", "/api/v1/role-assignments"]:
        assert client.post(path, json={}, headers=headers()).status_code in (404, 405)


def test_openapi_declares_only_read_endpoints(client):
    schema = client.get("/openapi.json").json()
    assert set(schema["paths"]) == {
        "/health", "/api/v1/me", "/api/v1/projects", "/api/v1/projects/{project_id}"
    }


def test_default_setup_fails_closed_without_oidc(monkeypatch):
    monkeypatch.delenv("AYNIQ_OIDC_CLIENT_ID", raising=False)
    with pytest.raises(RuntimeError, match="AYNIQ_OIDC_CLIENT_ID"):
        create_app()
