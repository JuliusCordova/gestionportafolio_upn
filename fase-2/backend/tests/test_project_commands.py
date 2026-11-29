"""Governance checks before a write port is invoked."""
import pytest

from ayniq_api.domain import Principal
from ayniq_api.project_commands import (
    CommandDenied, CommandConflict, create_direct_command,
    canonical_fingerprint, idempotency_identity,
)


class SpyPort:
    def __init__(self):
        self.calls = []

    def create_direct(self, **kwargs):
        self.calls.append(kwargs)
        return ({"project_id": "prj-demo"}, False)


REQUEST = {
    "name": "Synthetic project",
    "objective": "Proof",
    "origin_reason": "Explicit audit reason",
    "project_manager_id": "https://accounts.google.com|pm",
    "sponsor_id": "https://accounts.google.com|sponsor",
}


def actor(perms=frozenset({"project:create_direct"}), active=True):
    return Principal("https://accounts.google.com|creator", perms, frozenset(), active)


def test_authorized_request_delegates():
    port = SpyPort()
    result, replayed = create_direct_command(port, actor(), REQUEST, "idem-key-0001")
    assert result == {"project_id": "prj-demo"}
    assert not replayed and len(port.calls) == 1


@pytest.mark.parametrize("principal", [
    actor(frozenset()), actor(active=False),
])
def test_inactive_or_unprivileged_actor_never_writes(principal):
    port = SpyPort()
    with pytest.raises(CommandDenied):
        create_direct_command(port, principal, REQUEST, "idem-key-0001")
    assert port.calls == []


def test_same_pm_and_sponsor_prohibited():
    port = SpyPort()
    with pytest.raises(CommandConflict):
        create_direct_command(port, actor(), {**REQUEST, "sponsor_id": REQUEST["project_manager_id"]}, "idem-key-0001")
    assert port.calls == []


@pytest.mark.parametrize("key", ["", "a", "contains spaces", "x"*129])
def test_bad_idempotency_keys_never_write(key):
    port = SpyPort()
    with pytest.raises(CommandConflict):
        create_direct_command(port, actor(), REQUEST, key)
    assert port.calls == []


def test_fingerprint_order_insensitive_and_payload_change_detectable():
    assert canonical_fingerprint({"a": 1, "b": 2}) == canonical_fingerprint({"b": 2, "a": 1})
    assert canonical_fingerprint({"a": 1}) != canonical_fingerprint({"a": 2})


def test_idempotency_identity_includes_subject():
    assert idempotency_identity(actor(), "idem-key-0001") != idempotency_identity(
        Principal("https://accounts.google.com|another", frozenset(), frozenset()), "idem-key-0001"
    )
