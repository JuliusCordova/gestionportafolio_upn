"""Governed DIRECT project creation, transactional Firestore idempotency and audit.

V1 intentionally does not offer initiative conversion or agent-driven mutations.
"""
import hashlib
import json
from dataclasses import asdict
from typing import Protocol

from .domain import Principal


class CommandDenied(Exception):
    pass


class CommandConflict(Exception):
    pass


class CommandUnavailable(Exception):
    pass


class CreateDirectPort(Protocol):
    def create_direct(self, *, actor: Principal, request: dict, key: str) -> tuple[dict, bool]: ...


def canonical_fingerprint(request: dict) -> str:
    # Canonical request hash; different payload under same key => conflict.
    canonical = json.dumps(request, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def idempotency_identity(actor: Principal, key: str) -> str:
    return hashlib.sha256(f"{actor.user_id}|project:create_direct|{key}".encode()).hexdigest()


def authorize_create_direct(actor: Principal, request: dict) -> None:
    if not actor.active or "project:create_direct" not in actor.permissions:
        raise CommandDenied("Not authorized to create direct projects")
    if request["project_manager_id"] == request["sponsor_id"]:
        raise CommandConflict("Project manager and sponsor must be different")


def create_direct_command(
    port: CreateDirectPort, actor: Principal, request: dict, key: str
) -> tuple[dict, bool]:
    if not key or not 8 <= len(key) <= 128 or any(ord(c) < 33 or ord(c) > 126 for c in key):
        raise CommandConflict("Invalid Idempotency-Key")
    authorize_create_direct(actor, request)
    return port.create_direct(actor=actor, request=request, key=key)
