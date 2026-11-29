"""OIDC adapter unit tests: mock token verification, never network or secrets."""
import pytest
from fastapi import HTTPException

from ayniq_api.auth import GoogleOIDCVerifier, default_verifier


def test_google_verifier_requires_audience():
    with pytest.raises(ValueError, match="AYNIQ_OIDC_CLIENT_ID"):
        GoogleOIDCVerifier("")


def test_google_verifier_passes_expected_audience_to_google(monkeypatch):
    observed = {}

    def fake_verify(token, request, audience):
        observed.update(token=token, audience=audience)
        return {"iss": "https://accounts.google.com", "sub": "opaque-sub"}

    monkeypatch.setattr("ayniq_api.auth.id_token.verify_oauth2_token", fake_verify)
    subject = GoogleOIDCVerifier("web-client-id").verify("opaque-google-token")
    assert subject == "https://accounts.google.com|opaque-sub"
    assert observed == {"token": "opaque-google-token", "audience": "web-client-id"}


@pytest.mark.parametrize("claims", [
    {"iss": "https://malicious.example", "sub": "opaque-sub"},
    {"iss": "https://accounts.google.com", "sub": ""},
    {"iss": "", "sub": "opaque-sub"},
])
def test_issuer_or_subject_not_trusted(monkeypatch, claims):
    monkeypatch.setattr(
        "ayniq_api.auth.id_token.verify_oauth2_token",
        lambda token, request, audience: claims,
    )
    with pytest.raises(HTTPException) as exc:
        GoogleOIDCVerifier("web-client-id").verify("opaque")
    assert exc.value.status_code == 401


def test_invalid_token_is_rejected(monkeypatch):
    def invalid(token, request, audience):
        raise ValueError("Signature not valid")

    monkeypatch.setattr("ayniq_api.auth.id_token.verify_oauth2_token", invalid)
    with pytest.raises(HTTPException) as exc:
        GoogleOIDCVerifier("web-client-id").verify("invalid")
    assert exc.value.status_code == 401
    assert "signature" not in exc.value.detail.lower()


def test_default_verifier_uses_configured_audience(monkeypatch):
    monkeypatch.setenv("AYNIQ_OIDC_CLIENT_ID", "approved-web-client")
    assert default_verifier().audience == "approved-web-client"
