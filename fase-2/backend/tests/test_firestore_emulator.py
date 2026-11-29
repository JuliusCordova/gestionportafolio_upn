"""Actual Firestore Emulator tests. Never connect to cloud; intentionally skip without emulator."""
import os
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from ayniq_api.api import create_app
from ayniq_api.firestore_adapter import (
    FirestorePrincipalRepository, FirestoreProjectRepository, principal_document_id,
)
from ayniq_api.firestore_commands import FirestoreDirectProjectCommands


pytestmark = pytest.mark.skipif(
    not os.environ.get("FIRESTORE_EMULATOR_HOST"),
    reason="FIRESTORE_EMULATOR_HOST required (do not contact live Firestore)",
)


class StubIdentity:
    def verify(self, token):
        if token == "creator-token":
            return "https://accounts.google.com|creator-demo"
        if token == "viewer-token":
            return "https://accounts.google.com|viewer-demo"
        raise HTTPException(status_code=401, detail="Invalid test identity")


@pytest.fixture
def env():
    from google.cloud import firestore

    project = os.environ.get("GOOGLE_CLOUD_PROJECT", "demo-ayniq-emulator")
    # Never silently use a live environment.
    assert project.startswith("demo-")
    db = firestore.Client(project=project, database="ayniq-pilot")
    suffix = uuid4().hex[:14]
    creator = "https://accounts.google.com|creator-demo"
    viewer = "https://accounts.google.com|viewer-demo"
    pm = "https://accounts.google.com|pm-demo"
    sponsor = "https://accounts.google.com|sponsor-demo"
    for subject, permissions in ((creator, ["project:create_direct"]),
                                 (viewer, ["project:read"]), (pm, ["project:read"]),
                                 (sponsor, ["project:read"])):
        db.collection("users").document(principal_document_id(subject)).set({
            "user_id": subject, "permissions": permissions,
            "project_scopes": [], "active": True,
        })
    app = create_app(FirestoreProjectRepository(db), FirestorePrincipalRepository(db),
                     StubIdentity(), FirestoreDirectProjectCommands(db))
    payload = {
        "name": "Demo E2E " + suffix,
        "objective": "Probar persistencia atomicamente",
        "origin_reason": "Alta directa validada para pruebas E2E",
        "project_manager_id": pm,
        "sponsor_id": sponsor,
    }
    with TestClient(app) as client:
        yield db, client, payload, suffix


def post(client, payload, key, token="creator-token"):
    headers = {"Authorization": f"Bearer {token}",
               "Idempotency-Key": key}
    return client.post("/api/v1/projects", headers=headers, json=payload)


def test_create_replay_conflict_and_atomic_evidence(env):
    db, client, payload, suffix = env
    key = "idem-"+suffix
    first = post(client, payload, key)
    assert first.status_code == 201, first.text
    body = first.json()
    assert body["status"] == "DRAFT"
    assert body["revision"] == 1
    project_id = body["project_id"]
    prj = db.collection("projects").document(project_id)
    snap = prj.get()
    assert snap.exists and snap.to_dict()["origin"] == "DIRECT"
    assert snap.to_dict()["progress_reported_pct"] is None
    memberships = list(prj.collection("memberships").stream())
    assert {m.to_dict()["role"] for m in memberships} == {"project_manager", "project_sponsor"}
    # Read-scope projections are materialized in the same transaction.
    for subject in (payload["project_manager_id"], payload["sponsor_id"]):
        user = db.collection("users").document(principal_document_id(subject)).get().to_dict()
        assert project_id in user["project_scopes"]

    assert db.collection("audit_events").document(body["audit_event_id"]).get().exists
    outbox = db.collection("outbox_events").document(body["audit_event_id"]).get().to_dict()
    assert outbox["event_type"] == "ProjectCreated"
    assert outbox["delivery_state"] == "PENDING"
    assert "origin_reason" not in outbox["payload_safe"]

    replay = post(client, payload, key)
    assert replay.status_code == 200, replay.text
    assert replay.json() == body
    assert len(list(prj.collection("memberships").stream())) == 2
    assert len(list(db.collection("projects").where("name", "==", payload["name"]).stream())) == 1

    conflict = post(client, {**payload, "name": payload["name"]+" changed"}, key)
    assert conflict.status_code == 409
    assert prj.get().to_dict()["name"] == payload["name"]


def test_no_write_without_grant_or_key(env):
    db, client, payload, suffix = env
    key = "idem-"+suffix
    missing = post(client, payload, key, token="viewer-token")
    assert missing.status_code == 403
    no_key = client.post("/api/v1/projects", headers={"Authorization": "Bearer creator-token"}, json=payload)
    assert no_key.status_code == 400
    assert not list(db.collection("projects").where("name", "==", payload["name"]).stream())


def test_membership_validation_fails_atomically(env):
    db, client, payload, suffix = env
    payload = {**payload, "sponsor_id": "https://accounts.google.com|missing-sponsor"}
    result = post(client, payload, "idem-"+suffix)
    assert result.status_code == 409
    assert not list(db.collection("projects").where("name", "==", payload["name"]).stream())


def test_parallel_retries_return_single_project(env):
    db, client, payload, suffix = env
    key = "idem-parallel-"+suffix
    with ThreadPoolExecutor(max_workers=2) as executor:
        responses = list(executor.map(lambda _: post(client, payload, key), (1, 2)))
    assert sorted(r.status_code for r in responses) == [200, 201], [r.text for r in responses]
    assert responses[0].json()["project_id"] == responses[1].json()["project_id"]
    assert len(list(db.collection("projects").where("name", "==", payload["name"]).stream())) == 1
