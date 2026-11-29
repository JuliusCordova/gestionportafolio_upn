"""End-to-end application adapter checks (fake Firestore, never GCP)."""
from importlib import import_module
import sys

import pytest
from fastapi.testclient import TestClient
from fastapi import HTTPException

from ayniq_api.api import create_app
from ayniq_api.firestore_adapter import (
    FirestoreProjectRepository, FirestorePrincipalRepository, principal_document_id,
    InvalidStoredRecord,
)


class Snapshot:
    def __init__(self, value):
        self.exists = value is not None
        self.value = value

    def to_dict(self):
        return self.value


class Collection:
    def __init__(self, values, calls):
        self.values = values
        self.calls = calls

    def document(self, key):
        collection = self

        class Doc:
            def get(self):
                collection.calls.append(key)
                return Snapshot(collection.values.get(key))
        return Doc()

    def stream(self):
        raise AssertionError("Unscoped Firestore scan is prohibited")


class Database:
    def __init__(self, users, projects):
        self.users = users
        self.projects = projects
        self.calls = []

    def collection(self, collection_name):
        assert collection_name in {"users", "projects"}
        return Collection(getattr(self, collection_name), self.calls)


class Identity:
    def verify(self, token):
        if token != "valid":
            raise HTTPException(401, "Invalid token")
        return "https://accounts.google.com|demo-user"


def test_firestore_adapters_enforce_scope_in_http_api():
    subject = "https://accounts.google.com|demo-user"
    db = Database(
        users={principal_document_id(subject): {
            "user_id": subject, "permissions": ["project:read"],
            "project_scopes": ["visible"], "active": True}},
        projects={
            "visible": {"project_id": "visible", "name": "Visible demo",
                        "status": "DRAFT", "project_manager_id": "pm",
                        "sponsor_id": "s", "progress_reported_pct": None, "revision": 1},
            "secret": {"project_id": "secret", "name": "Private demo",
                       "status": "DRAFT", "project_manager_id": "pm",
                       "sponsor_id": "s", "progress_reported_pct": 77, "revision": 1},
        },
    )
    app = create_app(FirestoreProjectRepository(db), FirestorePrincipalRepository(db), Identity())
    client = TestClient(app)
    h = {"Authorization": "Bearer valid"}
    visible = client.get("/api/v1/projects", headers=h)
    assert visible.status_code == 200
    assert [p["project_id"] for p in visible.json()["items"]] == ["visible"]
    assert "Private" not in visible.text
    assert "secret" not in db.calls
    assert client.get("/api/v1/projects/secret", headers=h).status_code == 404
    assert "secret" not in db.calls


def test_corrupt_principal_fails_closed_without_disclosing_document():
    subject = "https://accounts.google.com|demo-user"
    db = Database(users={principal_document_id(subject): {
        "user_id": subject, "permissions": "platform_admin",
        "project_scopes": ["visible"], "active": True}}, projects={})
    client = TestClient(create_app(FirestoreProjectRepository(db),
                                   FirestorePrincipalRepository(db), Identity()))
    response = client.get("/api/v1/projects", headers={"Authorization": "Bearer valid"})
    assert response.status_code == 503
    assert "platform_admin" not in response.text


def test_server_refuses_implicit_store(monkeypatch):
    monkeypatch.delenv("AYNIQ_STORAGE_BACKEND", raising=False)
    # Deliberately import this entrypoint for validation; it must fail.
    sys.modules.pop("ayniq_api.server", None)
    with pytest.raises(RuntimeError, match="AYNIQ_STORAGE_BACKEND"):
        import_module("ayniq_api.server")
    sys.modules.pop("ayniq_api.server", None)


@pytest.mark.parametrize("database_id", ["", "(default)"])
def test_server_refuses_default_database(monkeypatch, database_id):
    monkeypatch.setenv("AYNIQ_STORAGE_BACKEND", "firestore")
    monkeypatch.setenv("AYNIQ_GCP_PROJECT_ID", "synthetic")
    monkeypatch.setenv("AYNIQ_FIRESTORE_DATABASE_ID", database_id)
    sys.modules.pop("ayniq_api.server", None)
    with pytest.raises(RuntimeError, match="isolated Firestore"):
        import_module("ayniq_api.server")
    sys.modules.pop("ayniq_api.server", None)
