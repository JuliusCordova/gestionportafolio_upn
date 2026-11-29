"""Firestore read adapters with strict, explicit tenant scope and no writes.

The principal record is keyed by sha256(verified issuer|sub), not the raw
subject, because Firestore document IDs cannot contain a slash.
"""
import hashlib
from collections.abc import Mapping

from .domain import Principal, Project


class InvalidStoredRecord(ValueError):
    """A persisted record failed schema validation; never return partial data."""


def principal_document_id(subject: str) -> str:
    if not subject or "|" not in subject:
        raise ValueError("Verified issuer|subject required")
    return hashlib.sha256(subject.encode("utf-8")).hexdigest()


def _string(data: Mapping, key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise InvalidStoredRecord(f"Invalid field: {key}")
    return value


def _required_string_list(data: Mapping, key: str) -> frozenset[str]:
    value = data.get(key)
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        raise InvalidStoredRecord(f"Invalid field: {key}")
    return frozenset(value)


def _boolean(data: Mapping, key: str) -> bool:
    value = data.get(key)
    if not isinstance(value, bool):
        raise InvalidStoredRecord(f"Invalid field: {key}")
    return value


class FirestorePrincipalRepository:
    """Verifies subject inside document, preventing hash/document mismatch."""
    def __init__(self, database):
        self._users = database.collection("users")

    def get_by_subject(self, subject: str) -> Principal | None:
        snap = self._users.document(principal_document_id(subject)).get()
        if not snap.exists:
            return None
        data = snap.to_dict()
        if not isinstance(data, dict) or _string(data, "user_id") != subject:
            raise InvalidStoredRecord("User identity does not match verified subject")
        return Principal(
            user_id=subject,
            permissions=_required_string_list(data, "permissions"),
            project_scopes=_required_string_list(data, "project_scopes"),
            active=_boolean(data, "active"),
        )


class FirestoreProjectRepository:
    """Only read exact allowlisted IDs; never stream every project then filter."""
    def __init__(self, database):
        self.database = database
        self._projects = database.collection("projects")

    def find_by_id(self, project_id: str) -> Project | None:
        if not project_id or "/" in project_id:
            return None
        snap = self._projects.document(project_id).get()
        if not snap.exists:
            return None
        data = snap.to_dict()
        if not isinstance(data, dict) or _string(data, "project_id") != project_id:
            raise InvalidStoredRecord("Project key mismatch")
        progress = data.get("progress_reported_pct")
        if progress is not None and (type(progress) is not int or not 0 <= progress <= 100):
            raise InvalidStoredRecord("Invalid progress_reported_pct")
        revision = data.get("revision")
        if type(revision) is not int or revision < 1:
            raise InvalidStoredRecord("Invalid revision")
        return Project(
            project_id=project_id,
            name=_string(data, "name"),
            status=_string(data, "status"),
            project_manager_id=_string(data, "project_manager_id"),
            sponsor_id=_string(data, "sponsor_id"),
            progress_reported_pct=progress,
            revision=revision,
        )

    def list_by_ids(self, project_ids: frozenset[str]) -> tuple[Project, ...]:
        # Scope enforced by application service; cap to avoid abusive fan-out.
        if len(project_ids) > 100:
            raise InvalidStoredRecord("Project scope exceeds read cap")
        projects = []
        for project_id in sorted(project_ids):
            project = self.find_by_id(project_id)
            if project is not None:
                projects.append(project)
        return tuple(projects)


def build_firestore_repositories(project_id: str, database_id: str):
    """Lazy import; only construct when explicitly configured for Firestore."""
    if not project_id or not database_id or database_id == "(default)":
        raise ValueError("Explicit GCP project and isolated Firestore database are required")
    from google.cloud import firestore
    database = firestore.Client(project=project_id, database=database_id)
    return FirestoreProjectRepository(database), FirestorePrincipalRepository(database)
