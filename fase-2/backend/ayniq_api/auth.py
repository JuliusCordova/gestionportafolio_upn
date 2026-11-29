"""Google OIDC validation. No user/role headers or disabled production auth."""
import os
from typing import Protocol

from fastapi import HTTPException
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token

from .domain import Principal, PrincipalRepository

_GOOGLE_ISSUERS = frozenset({"accounts.google.com", "https://accounts.google.com"})


class IdentityVerifier(Protocol):
    def verify(self, bearer_token: str) -> str: ...


class GoogleOIDCVerifier:
    def __init__(self, audience: str):
        if not audience:
            raise ValueError("AYNIQ_OIDC_CLIENT_ID is required")
        self.audience = audience

    def verify(self, bearer_token: str) -> str:
        try:
            claims = id_token.verify_oauth2_token(
                bearer_token, google_requests.Request(), self.audience
            )
        except (ValueError, Exception) as exc:
            raise HTTPException(status_code=401, detail="Invalid identity token") from exc
        issuer, subject = str(claims.get("iss", "")), str(claims.get("sub", ""))
        if issuer not in _GOOGLE_ISSUERS or not subject:
            raise HTTPException(status_code=401, detail="Invalid token issuer or subject")
        return f"{issuer}|{subject}"


def default_verifier() -> IdentityVerifier:
    audience = os.getenv("AYNIQ_OIDC_CLIENT_ID", "").strip()
    if not audience:
        # Fail closed rather than a disabled, header, or anonymous auth mode.
        raise RuntimeError("AYNIQ_OIDC_CLIENT_ID is missing; protected API cannot start")
    return GoogleOIDCVerifier(audience)


def resolve_actor(token: str, verifier: IdentityVerifier, principals: PrincipalRepository) -> Principal:
    subject = verifier.verify(token)
    actor = principals.get_by_subject(subject)
    if actor is None or not actor.active:
        raise HTTPException(status_code=403, detail="Access denied")
    return actor
