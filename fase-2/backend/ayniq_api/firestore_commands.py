"""Atomic create-only Firestore command adapter; never calls DataGob replace_all."""
import hashlib
from datetime import datetime, timedelta, timezone
from uuid import uuid4

from google.cloud import firestore

from .domain import Principal
from .firestore_adapter import principal_document_id
from .project_commands import (
    CommandConflict, CommandDenied, CommandUnavailable,
    canonical_fingerprint, idempotency_identity,
)


class FirestoreDirectProjectCommands:
    def __init__(self, database):
        self._db = database

    def create_direct(self, *, actor: Principal, request: dict, key: str):
        fingerprint = canonical_fingerprint(request)
        id_hash = idempotency_identity(actor, key)
        # IDs are stable across retries. No raw client token or OIDC subject in ID.
        project_id = "prj-" + id_hash[:24]
        event_id = "evt-" + id_hash[:24]
        idempotency_ref = self._db.collection("idempotency_keys").document(id_hash)
        project_ref = self._db.collection("projects").document(project_id)
        event_ref = self._db.collection("outbox_events").document(event_id)
        audit_ref = self._db.collection("audit_events").document(event_id)
        pm_ref = self._db.collection("users").document(principal_document_id(request["project_manager_id"]))
        sponsor_ref = self._db.collection("users").document(principal_document_id(request["sponsor_id"]))

        @firestore.transactional
        def do_create(tx):
            # Firestore requires reads before writes within a transaction.
            previous = idempotency_ref.get(transaction=tx)
            if previous.exists:
                record = previous.to_dict() or {}
                if record.get("request_hash") != fingerprint or record.get("actor_id") != actor.user_id:
                    raise CommandConflict("Idempotency key reused with another payload")
                if record.get("status") != "COMMITTED":
                    raise CommandConflict("Idempotency record not committed")
                response = record.get("response")
                if not isinstance(response, dict):
                    raise CommandConflict("Corrupt idempotency record")
                return response, True

            existing_project = project_ref.get(transaction=tx)
            pm = pm_ref.get(transaction=tx)
            sponsor = sponsor_ref.get(transaction=tx)
            if existing_project.exists:
                raise CommandConflict("Project ID already allocated")
            for snapshot, expected in ((pm, request["project_manager_id"]),
                                       (sponsor, request["sponsor_id"])):
                if not snapshot.exists:
                    raise CommandConflict("Project member not registered")
                data = snapshot.to_dict() or {}
                if data.get("user_id") != expected or data.get("active") is not True:
                    raise CommandConflict("Project member not active")

            now = datetime.now(timezone.utc)
            response = {
                "project_id": project_id,
                "status": "DRAFT",
                "revision": 1,
                "audit_event_id": event_id,
                "created_at": now.isoformat().replace("+00:00", "Z"),
            }
            project = {
                "project_id": project_id,
                "schema_version": "ayniq-project-v1",
                "origin": "DIRECT",
                "origin_reason": request["origin_reason"],
                "initiative_id": None,
                "name": request["name"],
                "objective": request["objective"],
                "project_manager_id": request["project_manager_id"],
                "sponsor_id": request["sponsor_id"],
                "status": "DRAFT",
                "progress_reported_pct": None,
                "revision": 1,
                "created_at": now,
                "updated_at": now,
                "created_by": actor.user_id,
                "updated_by": actor.user_id,
            }
            audit = {
                "event_id": event_id,
                "schema_version": "ayniq-audit-v1",
                "resource_type": "project",
                "resource_id": project_id,
                "action": "ProjectCreatedDirect",
                "actor_ref": hashlib.sha256(actor.user_id.encode()).hexdigest(),
                "outcome": "COMMITTED",
                "occurred_at": now,
            }
            outbox = {
                "event_id": event_id,
                "schema_version": "ayniq-event-v1",
                "event_type": "ProjectCreated",
                "aggregate_type": "project",
                "aggregate_id": project_id,
                "aggregate_revision": 1,
                "occurred_at": now,
                "payload_safe": {"origin": "DIRECT", "project_id": project_id},
                "delivery_state": "PENDING",
                "attempts": 0,
            }
            # Membership IDs are scoped, opaque and deterministic per role+subject.
            membership_specs = (
                ("project_manager", request["project_manager_id"]),
                ("project_sponsor", request["sponsor_id"]),
            )
            tx.create(project_ref, project)
            for role, subject in membership_specs:
                suffix = hashlib.sha256((role + "|" + subject).encode()).hexdigest()
                ref = project_ref.collection("memberships").document(suffix)
                tx.create(ref, {
                    "membership_id": suffix,
                    "project_id": project_id,
                    "user_id": subject,
                    "role": role,
                    "status": "ACTIVE",
                    "assigned_by": actor.user_id,
                    "assigned_at": now,
                    "revision": 1,
                })
            # Denormalized read scopes are updated atomically with memberships.
            # Revocation must remove these scopes and check authoritative membership
            # before production (SDD-11/12); do not treat snapshot as sole authority.
            tx.update(pm_ref, {"project_scopes": firestore.ArrayUnion([project_id])})
            tx.update(sponsor_ref, {"project_scopes": firestore.ArrayUnion([project_id])})
            tx.create(audit_ref, audit)
            tx.create(event_ref, outbox)
            tx.create(idempotency_ref, {
                "actor_id": actor.user_id,
                "request_hash": fingerprint,
                "response": response,
                "status": "COMMITTED",
                "created_at": now,
                "expires_at": now + timedelta(days=7),
            })
            return response, False

        try:
            return do_create(self._db.transaction())
        except (CommandConflict, CommandDenied):
            raise
        except Exception as exc:
            # Fail closed: infra errors never become a false confirmation.
            raise CommandUnavailable("Project creation temporarily unavailable") from exc
