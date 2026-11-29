"""Restricted Cloud Run entrypoint; no implicit default Firestore or demo store."""
import os

from .api import create_app
from .firestore_adapter import build_firestore_repositories
from .firestore_commands import FirestoreDirectProjectCommands


def build_app():
    backend = os.getenv("AYNIQ_STORAGE_BACKEND", "").strip().lower()
    if backend != "firestore":
        raise RuntimeError("AYNIQ_STORAGE_BACKEND must be firestore for server startup")
    gcp_project = os.getenv("AYNIQ_GCP_PROJECT_ID", "").strip()
    database_id = os.getenv("AYNIQ_FIRESTORE_DATABASE_ID", "").strip()
    if not gcp_project or not database_id or database_id == "(default)":
        raise RuntimeError("Explicit GCP project and isolated Firestore database required")
    # The identity verifier in create_app also requires a Google OIDC audience.
    projects, principals = build_firestore_repositories(gcp_project, database_id)
    commands = FirestoreDirectProjectCommands(projects.database)
    return create_app(projects=projects, principals=principals, commands=commands)


app = build_app()
