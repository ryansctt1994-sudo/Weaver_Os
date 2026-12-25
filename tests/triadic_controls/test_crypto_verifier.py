import base64
from datetime import datetime, timedelta, timezone
from typing import Any

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ed25519
from weaver_runtime.replay_cache import InMemoryReplayCache
from weaver_verifier.crypto import (
    CryptoVerifier,
    build_signing_object,
    compute_payload_hash,
)


def b64url_nopad(data: bytes) -> str:
    """Encode bytes as base64url without padding."""

    return base64.urlsafe_b64encode(data).decode("utf-8").rstrip("=")


def iso_offset(seconds: int) -> str:
    return (
        (datetime.now(timezone.utc) + timedelta(seconds=seconds))
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )


@pytest.fixture
def keypair():
    signing_key = ed25519.Ed25519PrivateKey.generate()
    public_key = signing_key.public_key()
    public_key_bytes = public_key.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    return signing_key, b64url_nopad(public_key_bytes)


@pytest.fixture
def mock_registry(keypair):
    _, public_key_b64url = keypair
    return {
        "valid_from": iso_offset(-3600),
        "valid_until": iso_offset(3600),
        "issuers": [
            {
                "issuer_id": "11111111-1111-4111-8111-111111111111",
                "key_id": "22222222-2222-4222-8222-222222222222",
                "public_key_encoding": "base64url",
                "public_key": public_key_b64url,
                "key_type": "ed25519",
                "status": "ACTIVE",
                "issued_at": iso_offset(-3600),
                "expires_at": iso_offset(3600),
                "assigned_roles": ["role-level-4-grant"],
            }
        ],
        "roles": [
            {
                "role_id": "role-level-4-grant",
                "separation_group": "group-alpha",
                "may_grant_authority": True,
                "may_revoke_or_refuse": False,
                "max_grant_level": 4,
                "can_participate_in_quorum": True,
                "allowed_scopes": {
                    "systems": ["rover-7"],
                    "regions": ["sector-7"],
                    "tasks": ["navigate"],
                    "max_authority_duration_sec": 7200,
                },
            }
        ],
    }


def authority_payload(level: int = 3) -> dict:
    return {
        "token_id": "33333333-3333-4333-8333-333333333333",
        "system_id": "rover-7",
        "authority_level": level,
        "scope": {"task": "navigate", "region": "sector-7"},
    }


def signed_envelope(
    signing_key,
    *,
    nonce: str,
    inner_payload: dict | None = None,
    payload_hash: str | None = None,
    scope_hash: str = "b" * 64,
    system_id: str = "rover-7",
    valid_from: str | None = None,
    valid_until: str | None = None,
    signed_at: str | None = None,
):
    issuer_id = "11111111-1111-4111-8111-111111111111"
    key_id = "22222222-2222-4222-8222-222222222222"
    effective_hash = payload_hash or compute_payload_hash(inner_payload or authority_payload())
    envelope: dict[str, Any] = {
        "payload_type": "AUTHORITY_TOKEN",
        "payload_schema_version": "0.4.0",
        "payload_hash_alg": "sha256",
        "payload_hash": effective_hash,
        "signing_domain": "triadic-controls:v0.4.0:authority-token",
        "replay_domain": {
            "system_id": system_id,
            "scope_hash": scope_hash,
            "valid_from": valid_from or iso_offset(-60),
            "valid_until": valid_until or iso_offset(3600),
        },
        "signatures": [],
    }
    signing_message = build_signing_object(
        signing_domain=envelope["signing_domain"],
        payload_type=envelope["payload_type"],
        payload_schema_version=envelope["payload_schema_version"],
        payload_hash=envelope["payload_hash"],
        replay_domain=envelope["replay_domain"],
        nonce_or_sequence=nonce,
    )
    signature_bytes = signing_key.sign(signing_message)
    envelope["signatures"].append(
        {
            "issuer_id": issuer_id,
            "key_id": key_id,
            "algorithm": "ed25519",
            "signature_encoding": "base64url",
            "signature": b64url_nopad(signature_bytes),
            "nonce_or_sequence": nonce,
            "signed_at": signed_at or iso_offset(0),
        }
    )
    return envelope


def test_valid_envelope_then_replay_detected(keypair, mock_registry):
    signing_key, _ = keypair
    cache = InMemoryReplayCache()
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=cache)
    payload = authority_payload(level=4)
    envelope = signed_envelope(signing_key, nonce="seq-0001", inner_payload=payload)

    result_1 = verifier.verify_authority_token(envelope, requested_level=4, inner_payload=payload)
    assert result_1.is_valid is False
    assert "INSUFFICIENT_QUORUM" in result_1.failure_codes

    # A refused envelope consumes no nonce, so presenting it again is refused for the same
    # reason (quorum), not as a replay.
    result_2 = verifier.verify_authority_token(envelope, requested_level=4, inner_payload=payload)
    assert result_2.is_valid is False
    assert "INSUFFICIENT_QUORUM" in result_2.failure_codes
    assert "REPLAY_DETECTED" not in result_2.failure_codes


def test_appended_junk_block_does_not_burn_valid_signers_nonce(keypair, mock_registry):
    signing_key, _ = keypair
    cache = InMemoryReplayCache()
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=cache)
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key, nonce="seq-junk", inner_payload=payload, scope_hash="9" * 64
    )
    poisoned = {
        **envelope,
        "signatures": envelope["signatures"]
        + [
            {
                **envelope["signatures"][0],
                "issuer_id": "99999999-9999-4999-8999-999999999999",
                "key_id": "88888888-8888-4888-8888-888888888888",
            }
        ],
    }

    result_1 = verifier.verify_authority_token(poisoned, requested_level=3, inner_payload=payload)
    assert result_1.is_valid is False
    assert "UNKNOWN_ISSUER" in result_1.failure_codes

    result_2 = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)
    assert result_2.is_valid is True


def test_valid_level_3_envelope_then_replay_detected(keypair, mock_registry):
    signing_key, _ = keypair
    cache = InMemoryReplayCache()
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=cache)
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-0002",
        inner_payload=payload,
        scope_hash="d" * 64,
    )

    result_1 = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)
    assert result_1.is_valid is True
    assert result_1.ledger_event_type == "TOKEN_SIGNATURE_VALIDATED"
    assert result_1.effective_max_authority_level == 3

    result_2 = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)
    assert result_2.is_valid is False
    assert "REPLAY_DETECTED" in result_2.failure_codes


def test_role_excluded_from_quorum_cannot_authorize(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["roles"][0]["can_participate_in_quorum"] = False
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-no-quorum-participation",
        inner_payload=payload,
        scope_hash="f" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["ISSUER_ROLE_UNAUTHORIZED"]


def test_role_scope_rejects_disallowed_system(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-scope-system",
        inner_payload=payload,
        system_id="rover-8",
        scope_hash="a" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["SCOPE_NOT_ALLOWED"]


def test_role_scope_rejects_disallowed_region(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    payload["scope"]["region"] = "sector-9"
    envelope = signed_envelope(
        signing_key,
        nonce="seq-scope-region",
        inner_payload=payload,
        scope_hash="c" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["SCOPE_NOT_ALLOWED"]


def test_role_scope_rejects_disallowed_task(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    payload["scope"]["task"] = "drill"
    envelope = signed_envelope(
        signing_key,
        nonce="seq-scope-task",
        inner_payload=payload,
        scope_hash="e" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["SCOPE_NOT_ALLOWED"]


def test_role_duration_limit_rejects_excessive_authority_window(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["roles"][0]["allowed_scopes"]["max_authority_duration_sec"] = 60
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-duration-exceeded",
        inner_payload=payload,
        valid_from=iso_offset(-60),
        valid_until=iso_offset(3600),
        scope_hash="1" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["AUTHORITY_DURATION_EXCEEDED"]


def test_invalid_public_key_encoding_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["issuers"][0]["public_key_encoding"] = "pem"
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-invalid-key-encoding",
        inner_payload=payload,
        scope_hash="2" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["INVALID_KEY_ENCODING"]


def test_key_type_mismatch_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["issuers"][0]["key_type"] = "rsa"
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-key-type-mismatch",
        inner_payload=payload,
        scope_hash="3" * 64,
    )

    result = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)

    assert result.is_valid is False
    assert result.failure_codes == ["KEY_TYPE_MISMATCH"]


def test_invalid_signature_does_not_poison_replay_cache(keypair, mock_registry):
    signing_key, _ = keypair
    cache = InMemoryReplayCache()
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=cache)
    payload = authority_payload(level=3)
    envelope = signed_envelope(
        signing_key,
        nonce="seq-invalid-first",
        inner_payload=payload,
        scope_hash="4" * 64,
    )
    poisoned_attempt = {
        **envelope,
        "signatures": [
            {
                **envelope["signatures"][0],
                "signature": (
                    ("A" if envelope["signatures"][0]["signature"][0] != "A" else "B")
                    + envelope["signatures"][0]["signature"][1:]
                ),
            }
        ],
    }

    result_1 = verifier.verify_authority_token(
        poisoned_attempt, requested_level=3, inner_payload=payload
    )
    assert result_1.is_valid is False
    assert result_1.failure_codes == ["INVALID_SIGNATURE"]

    result_2 = verifier.verify_authority_token(envelope, requested_level=3, inner_payload=payload)
    assert result_2.is_valid is True
    assert result_2.ledger_event_type == "TOKEN_SIGNATURE_VALIDATED"


def test_tampered_payload_hash_mismatch_fails_closed(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    original_payload = authority_payload(level=3)
    tampered_payload = authority_payload(level=5)
    envelope = signed_envelope(signing_key, nonce="seq-tampered", inner_payload=original_payload)

    result = verifier.verify_authority_token(
        envelope, requested_level=3, inner_payload=tampered_payload
    )
    assert result.is_valid is False
    assert result.failure_codes == ["PAYLOAD_HASH_MISMATCH"]


def test_key_case_change_payload_hash_mismatch_fails_closed(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    original_payload = authority_payload(level=3)
    case_changed_payload = {
        "Token_id": original_payload["token_id"],
        "system_id": original_payload["system_id"],
        "authority_level": original_payload["authority_level"],
        "scope": original_payload["scope"],
    }
    envelope = signed_envelope(signing_key, nonce="seq-case", inner_payload=original_payload)

    result = verifier.verify_authority_token(
        envelope, requested_level=3, inner_payload=case_changed_payload
    )
    assert result.is_valid is False
    assert result.failure_codes == ["PAYLOAD_HASH_MISMATCH"]


def test_expired_replay_domain_rejected_before_signature_acceptance(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(
        signing_key,
        nonce="seq-expired",
        valid_from=iso_offset(-7200),
        valid_until=iso_offset(-3600),
    )

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert result.ledger_event_type == "TIME_ATTESTATION_FAILED"
    assert result.failure_codes == ["TIME_WINDOW_INVALID"]


def test_future_replay_domain_rejected_before_signature_acceptance(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(
        signing_key,
        nonce="seq-future",
        valid_from=iso_offset(3600),
        valid_until=iso_offset(7200),
    )

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert result.ledger_event_type == "TIME_ATTESTATION_FAILED"
    assert result.failure_codes == ["TIME_WINDOW_INVALID"]


def test_expired_key_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["issuers"][0]["issued_at"] = iso_offset(-7200)
    mock_registry["issuers"][0]["expires_at"] = iso_offset(-3600)
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(signing_key, nonce="seq-expired-key")

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert "KEY_EXPIRED" in result.failure_codes


def test_not_yet_issued_key_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["issuers"][0]["issued_at"] = iso_offset(3600)
    mock_registry["issuers"][0]["expires_at"] = iso_offset(7200)
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(signing_key, nonce="seq-future-key")

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert "KEY_EXPIRED" in result.failure_codes


def test_malformed_signed_at_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(
        signing_key,
        nonce="seq-malformed-time",
        signed_at="not-a-timestamp",
    )

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert "TIME_WINDOW_INVALID" in result.failure_codes


def test_future_registry_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["valid_from"] = iso_offset(3600)
    mock_registry["valid_until"] = iso_offset(7200)
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(signing_key, nonce="seq-future-registry")

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert result.failure_codes == ["REGISTRY_EXPIRED"]


def test_stale_registry_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["valid_from"] = iso_offset(-7200)
    mock_registry["valid_until"] = iso_offset(-3600)
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(signing_key, nonce="seq-stale-registry")

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert result.failure_codes == ["REGISTRY_EXPIRED"]


def test_malformed_registry_time_rejected(keypair, mock_registry):
    signing_key, _ = keypair
    mock_registry["valid_from"] = "INVALID_DATE"
    verifier = CryptoVerifier(key_registry=mock_registry, replay_cache=InMemoryReplayCache())
    envelope = signed_envelope(signing_key, nonce="seq-malformed-registry")

    result = verifier.verify_authority_token(envelope, requested_level=3)
    assert result.is_valid is False
    assert result.failure_codes == ["TIME_WINDOW_INVALID"]
