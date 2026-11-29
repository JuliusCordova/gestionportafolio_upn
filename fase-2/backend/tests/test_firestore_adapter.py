"""Unit tests for Firestore repositories using a fake API, no network or GCP."""
import pytest

from ayniq_api.domain import Principal
from ayniq_api.firestore_adapter import (
    FirestorePrincipalRepository, FirestoreProjectRepository,
    InvalidStoredRecord, principal_document_id, build_firestore_repositories,
)


class Snapshot:
    def __init__(self, data=None):
        self.exists = data is not None
        self._data = data

    def to_dict(self):
        return self._data


class Document:
    def __init__(self, content, lookups, key):
        self._content = content
        self._lookups = lookups
        self._key = key

    def get(self):
        self._lookups.append(self._key)
        return Snapshot(self._content.get(self._key))


class Collection:
    def __init__(self, content, lookups):
        self._content = content
        self._lookups = lookups

    def document(self, key):
        assert "/" not in key
        return Document(self._content, self._lookups, key)

    def stream(self):
        raise AssertionError("Global stream is forbidden")


class FakeFirestore:
    def __init__(self, users=None, projects=None):
        self.users = users or {}
        self.projects = projects or {}
        self.lookups = []

    def collection(self, name):
        assert name in ("users", "projects")
        return Collection(getattr(self, name), self.lookups)


def project(project_id, **overrides):
    data = {"project_id": project_id, "name": f"Demo {project_id}",
            "status": "DRAFT", "project_manager_id": "pm",
            "sponsor_id": "sponsor", "progress_reported_pct": None, "revision": 1}
    data.update(overrides)
    return data


def test_principal_subject_uses_hash_key_and_revalidates_document():
    subject = "https://accounts.google.com|abc"
    key = principal_document_id(subject)
    assert "/" not in key and len(key) == 64
    fake = FakeFirestore(users={key: {"user_id": subject, "permissions": ["project:read"],
                                       "project_scopes": ["p-001"], "active": True}})
    actor = FirestorePrincipalRepository(fake).get_by_subject(subject)
    assert actor == Principal(subject, frozenset({"project:read"}), frozenset({"p-001"}), True)
    assert fake.lookups == [key]


def test_wrong_subject_in_record_is_rejected():
    subject = "https://accounts.google.com|abc"
    fake = FakeFirestore(users={principal_document_id(subject): {
        "user_id": "https://accounts.google.com|attacker",
        "permissions": ["project:read"], "project_scopes": ["p-001"], "active": True}})
    with pytest.raises(InvalidStoredRecord):
        FirestorePrincipalRepository(fake).get_by_subject(subject)


@pytest.mark.parametrize("data", [
    {"permissions": [], "project_scopes": [], "active": True},
    {"user_id": "https://accounts.google.com|abc", "permissions": "admin",
     "project_scopes": [], "active": True},
    {"user_id": "https://accounts.google.com|abc", "permissions": [],
     "project_scopes": ["p-001"], "active": "true"},
])
def test_invalid_user_record_fails_closed(data):
    subject = "https://accounts.google.com|abc"
    fake = FakeFirestore(users={principal_document_id(subject): data})
    with pytest.raises(InvalidStoredRecord):
        FirestorePrincipalRepository(fake).get_by_subject(subject)


def test_scoped_project_read_never_streams_entire_collection():
    fake = FakeFirestore(projects={
        "p-001": project("p-001"),
        "p-002": project("p-002"),
        "p-003": project("p-003")})
    result = FirestoreProjectRepository(fake).list_by_ids(frozenset({"p-001", "p-003"}))
    assert [x.project_id for x in result] == ["p-001", "p-003"]
    assert fake.lookups == ["p-001", "p-003"]


def test_missing_project_and_invalid_id_do_not_read_outside_scope():
    fake = FakeFirestore()
    repo = FirestoreProjectRepository(fake)
    assert repo.find_by_id("unknown") is None
    assert repo.find_by_id("projects/secret") is None
    assert fake.lookups == ["unknown"]


@pytest.mark.parametrize("change", [
    {"project_id": "p-other"},
    {"revision": 0}, {"revision": True},
    {"progress_reported_pct": 101}, {"progress_reported_pct": False},
    {"progress_reported_pct": -2},
])
def test_corrupt_project_record_is_rejected(change):
    fake = FakeFirestore(projects={"p-001": {**project("p-001"), **change}})
    with pytest.raises(InvalidStoredRecord):
        FirestoreProjectRepository(fake).find_by_id("p-001")


def test_scope_read_cap():
    fake = FakeFirestore()
    with pytest.raises(InvalidStoredRecord):
        FirestoreProjectRepository(fake).list_by_ids(frozenset(str(x) for x in range(101)))
    assert fake.lookups == []


@pytest.mark.parametrize("project_id,database_id", [
    ("", "ayniq-pilot"), ("my-project", ""),
    ("my-project", "(default)"),
])
def test_firestore_requires_isolated_explicit_database(project_id, database_id):
    with pytest.raises(ValueError):
        build_firestore_repositories(project_id, database_id)


def test_unconfigured_project_is_not_a_zero_progress_project():
    fake = FakeFirestore(projects={"p-001": project("p-001")})
    assert FirestoreProjectRepository(fake).find_by_id("p-001").progress_reported_pct is None
