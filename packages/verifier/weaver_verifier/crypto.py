"""CryptoVerifier core for triadic-controls TSC-001C.

Moved from ``triadic_controls/crypto/verifier.py`` (outline step 4). The old path is a
re-export shim. Under UADR-0001 this module imports contracts only: its single write
path is the ``ReplayCacheProtocol`` object the caller injects, which lives in runtime.

This module is the pilot mathematical gatekeeper for cryptographic authority
claims. It verifies domain-separated Ed25519 signatures over canonical JSON
signing objects, checks issuer role authorization, enforces separation-group
quorum, applies role scope and duration policy, and applies replay protection
through ReplayCacheProtocol.

Important boundary: this module proves cryptographic authorization claims. It
does not prove human legitimacy.
"""

from __future__ import annotations

import base64
import copy
import hashlib
import json
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import jsonschema
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012
from weaver_contracts.registry_sequence import (
    MAX_REGISTRY_SEQUENCE,
    RegistrySequenceStoreProtocol,
)
from weaver_contracts.replay import ReplayCacheProtocol, generate_replay_key
from weaver_contracts.signing_policy import check_signing_policy


@dataclass
class VerificationResult:
    is_valid: bool
    ledger_event_type: str
    failure_codes: list[str]
    verified_issuers: list[str]
    verification_time: str
    effective_max_authority_level: int | None = None
    failure_details: str | None = None
    verified_keys: list[str] | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "is_valid": self.is_valid,
            "effective_max_authority_level": self.effective_max_authority_level,
            "ledger_event_type": self.ledger_event_type,
            "failure_codes": self.failure_codes,
            "verified_issuers": self.verified_issuers,
            "verified_keys": self.verified_keys or [],
            "verification_time": self.verification_time,
            "failure_details": self.failure_details,
        }


def canonicalize_json(data: dict[str, Any]) -> bytes:
    return json.dumps(
        data, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def compute_payload_hash(inner_payload: dict[str, Any]) -> str:
    return hashlib.sha256(canonicalize_json(inner_payload)).hexdigest()


def validate_payload_hash(
    inner_payload: dict[str, Any], claimed_hash: str
) -> tuple[bool, str | None]:
    if compute_payload_hash(inner_payload) != claimed_hash:
        return False, "PAYLOAD_HASH_MISMATCH"
    return True, None


def build_signing_object(
    signing_domain: str,
    payload_type: str,
    payload_schema_version: str,
    payload_hash: str,
    replay_domain: dict[str, str],
    nonce_or_sequence: str,
) -> bytes:
    signing_obj = {
        "signing_domain": signing_domain,
        "payload_type": payload_type,
        "payload_schema_version": payload_schema_version,
        "payload_hash": payload_hash,
        "replay_domain": replay_domain,
        "nonce_or_sequence": nonce_or_sequence,
    }
    return canonicalize_json(signing_obj)


def parse_iso8601_utc(value: str) -> float:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid timestamp: {value!r}") from exc
    if parsed.tzinfo is None:
        raise ValueError(f"timestamp must include timezone: {value!r}")
    return parsed.astimezone(timezone.utc).timestamp()


def validate_time_window(
    valid_from: str, valid_until: str, now_ts: float | None = None
) -> tuple[bool, float | None]:
    now = now_ts if now_ts is not None else time.time()
    try:
        start_ts = parse_iso8601_utc(valid_from)
        end_ts = parse_iso8601_utc(valid_until)
    except ValueError:
        return False, None
    if start_ts >= end_ts:
        return False, None
    if not (start_ts <= now < end_ts):
        return False, None
    return True, end_ts


def validate_registry_freshness(
    registry: dict[str, Any], now_ts: float | None = None
) -> tuple[bool, str | None]:
    now = now_ts if now_ts is not None else time.time()
    try:
        valid_from_ts = parse_iso8601_utc(registry["valid_from"])
        valid_until_ts = parse_iso8601_utc(registry["valid_until"])
    except (KeyError, ValueError):
        return False, "TIME_WINDOW_INVALID"
    if valid_from_ts >= valid_until_ts:
        return False, "TIME_WINDOW_INVALID"
    if now < valid_from_ts or now >= valid_until_ts:
        return False, "REGISTRY_EXPIRED"
    return True, None


def validate_key_lifecycle(
    issuer_record: dict[str, Any], signed_at: str
) -> tuple[bool, str | None]:
    try:
        signed_at_ts = parse_iso8601_utc(signed_at)
        issued_at_ts = parse_iso8601_utc(issuer_record["issued_at"])
        expires_at_ts = parse_iso8601_utc(issuer_record["expires_at"])
    except (KeyError, ValueError):
        return False, "TIME_WINDOW_INVALID"
    if issued_at_ts >= expires_at_ts:
        return False, "KEY_EXPIRED"
    if signed_at_ts < issued_at_ts or signed_at_ts >= expires_at_ts:
        return False, "KEY_EXPIRED"
    return True, None


def validate_key_material(issuer_record: dict[str, Any]) -> tuple[bool, str | None]:
    if issuer_record.get("public_key_encoding", "base64url") != "base64url":
        return False, "INVALID_KEY_ENCODING"
    if issuer_record.get("key_type", "ed25519") != "ed25519":
        return False, "KEY_TYPE_MISMATCH"
    return True, None


def validate_scope(
    policy: dict[str, Any], inner_payload: dict[str, Any] | None, replay_domain: dict[str, str]
) -> tuple[bool, str | None]:
    allowed = policy.get("allowed_scopes") or {}
    if not allowed:
        return True, None

    system_id = replay_domain.get("system_id")
    if allowed.get("systems") and system_id not in allowed["systems"]:
        return False, "SCOPE_NOT_ALLOWED"

    if inner_payload is None:
        return True, None

    payload_scope = inner_payload.get("scope", {})
    region = payload_scope.get("region")
    task = payload_scope.get("task")
    if allowed.get("regions") and region not in allowed["regions"]:
        return False, "SCOPE_NOT_ALLOWED"
    if allowed.get("tasks") and task not in allowed["tasks"]:
        return False, "SCOPE_NOT_ALLOWED"
    return True, None


def validate_authority_duration(
    policy: dict[str, Any], replay_domain: dict[str, str]
) -> tuple[bool, str | None]:
    limit = (policy.get("allowed_scopes") or {}).get("max_authority_duration_sec")
    if limit is None:
        return True, None
    try:
        start_ts = parse_iso8601_utc(replay_domain["valid_from"])
        end_ts = parse_iso8601_utc(replay_domain["valid_until"])
    except (KeyError, ValueError):
        return False, "TIME_WINDOW_INVALID"
    if end_ts - start_ts > float(limit):
        return False, "AUTHORITY_DURATION_EXCEEDED"
    return True, None


def _decode_base64url_nopad(data: str) -> bytes:
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def verify_signature(public_key_b64url: str, signature_b64url: str, message: bytes) -> bool:
    try:
        public_key_bytes = _decode_base64url_nopad(public_key_b64url)
        signature_bytes = _decode_base64url_nopad(signature_b64url)
        public_key = Ed25519PublicKey.from_public_bytes(public_key_bytes)
        public_key.verify(signature_bytes, message)
        return True
    except (ValueError, TypeError, InvalidSignature):
        return False


def verify_registry_root_signature(registry: dict[str, Any], root_public_key_b64url: str) -> bool:
    claimed_signature = registry.get("registry_signature")
    if not claimed_signature:
        return False
    canonical_target = copy.deepcopy(registry)
    canonical_target.pop("registry_signature", None)
    return verify_signature(
        root_public_key_b64url, claimed_signature, canonicalize_json(canonical_target)
    )


def _registry_content_digest(registry: dict[str, Any]) -> str:
    """SHA-256 of the canonical registry without ``registry_signature`` (the signed content)."""
    content = copy.deepcopy(registry)
    content.pop("registry_signature", None)
    return hashlib.sha256(canonicalize_json(content)).hexdigest()


def _advance_registry_sequence(
    registry: dict[str, Any], store: RegistrySequenceStoreProtocol
) -> None:
    """Refuse a rolled-back or conflicting registry; raise ``ValueError`` on refusal."""
    registry_id = registry.get("registry_id")
    sequence = registry.get("registry_sequence")
    if not isinstance(registry_id, str) or not registry_id:
        raise ValueError("CRITICAL: Key registry has no registry_id for rollback protection.")
    if type(sequence) is not int or not 0 <= sequence <= MAX_REGISTRY_SEQUENCE:
        raise ValueError(
            "CRITICAL: Key registry registry_sequence must be an integer in "
            f"[0, {MAX_REGISTRY_SEQUENCE}] for rollback protection."
        )
    refusal = store.advance(registry_id, sequence, _registry_content_digest(registry))
    if refusal is not None:
        raise ValueError(
            f"CRITICAL: {refusal}: key registry {registry_id} at sequence {sequence} is older "
            "than, or conflicts with, a registry this verifier's sequence store already "
            "accepted. Trust boundary compromised."
        )


def verify_role(
    issuer_record: dict[str, Any],
    role_policies: dict[str, dict[str, Any]],
    requested_level: int,
    is_refusal: bool,
    replay_domain: dict[str, str],
    inner_payload: dict[str, Any] | None = None,
) -> tuple[bool, str | None, str | None]:
    for role_id in issuer_record.get("assigned_roles", []):
        policy = role_policies.get(role_id)
        if not policy:
            continue
        if not policy.get("can_participate_in_quorum", False):
            continue
        scope_valid, scope_failure = validate_scope(policy, inner_payload, replay_domain)
        if not scope_valid:
            return False, None, scope_failure
        duration_valid, duration_failure = validate_authority_duration(policy, replay_domain)
        if not duration_valid:
            return False, None, duration_failure
        if is_refusal:
            if policy.get("may_revoke_or_refuse", False):
                return True, policy.get("separation_group"), None
        elif (
            policy.get("may_grant_authority", False)
            and policy.get("max_grant_level", 0) >= requested_level
        ):
            return True, policy.get("separation_group"), None
    return False, None, "ISSUER_ROLE_UNAUTHORIZED"


def verify_quorum(verified_separation_groups: set[str], requested_level: int) -> bool:
    return len(verified_separation_groups) >= (2 if requested_level >= 4 else 1)


def build_schema_registry(schemas: dict[str, dict[str, Any]]) -> Registry:
    registry = Registry()
    for name, schema in schemas.items():
        schema_id = schema.get("$id") or f"https://triadic.controls/schemas/{name}.schema.json"
        resource = Resource.from_contents(schema, default_specification=DRAFT202012)
        registry = registry.with_resource(schema_id, resource)
        registry = registry.with_resource(f"{name}.schema.json", resource)
    return registry


class CryptoVerifier:
    def __init__(
        self,
        key_registry: dict[str, Any],
        replay_cache: ReplayCacheProtocol,
        schemas: dict[str, dict[str, Any]] | None = None,
        root_public_key_b64url: str | None = None,
        registry_sequence_store: RegistrySequenceStoreProtocol | None = None,
    ):
        if registry_sequence_store is not None and root_public_key_b64url is None:
            # Advancing the mark for an unauthenticated registry would let anyone lock out
            # the real one by presenting a huge sequence.
            raise ValueError(
                "CRITICAL: registry rollback protection requires a root-signed registry; "
                "pass root_public_key_b64url together with registry_sequence_store."
            )
        # Work on a private copy: the registry checked below is the registry used, and
        # later edits to the caller's dict cannot change either.
        key_registry = copy.deepcopy(key_registry)
        self.schemas = schemas or {}
        self.schema_registry = build_schema_registry(self.schemas) if self.schemas else None
        if "key_registry" in self.schemas:
            try:
                jsonschema.Draft202012Validator(
                    self.schemas["key_registry"], registry=self.schema_registry
                ).validate(key_registry)
            except ValidationError as exc:
                raise ValueError(
                    f"CRITICAL: Key registry failed schema validation: {exc.message}"
                ) from exc
        if root_public_key_b64url is not None and not verify_registry_root_signature(
            key_registry, root_public_key_b64url
        ):
            raise ValueError(
                "CRITICAL: Key registry failed root signature verification. "
                "Trust boundary compromised."
            )
        # Build every piece of verifier state before touching the sequence store, so a
        # registry that cannot be used never moves the persistent high-water mark.
        issuers = {
            f"{issuer['issuer_id']}|{issuer['key_id']}": issuer
            for issuer in key_registry.get("issuers", [])
        }
        issuer_ids = {issuer.get("issuer_id") for issuer in key_registry.get("issuers", [])}
        roles = {role["role_id"]: role for role in key_registry.get("roles", [])}
        if registry_sequence_store is not None:
            # A signed registry outside its window (for example a future one presented
            # early) would otherwise lock out the current registry until it became valid.
            fresh, freshness_failure = validate_registry_freshness(key_registry)
            if not fresh:
                raise ValueError(
                    f"CRITICAL: {freshness_failure}: key registry is outside its validity "
                    "window and cannot advance the rollback high-water mark."
                )
            # Last fallible step, and only after the root signature has verified, so only
            # authenticated, usable registries can move the mark.
            _advance_registry_sequence(key_registry, registry_sequence_store)
        self.registry = key_registry
        self.replay_cache = replay_cache
        self._issuers = issuers
        self._issuer_ids = issuer_ids
        self._roles = roles

    def _get_iso_now(self) -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def _validate_envelope_schema(self, envelope: dict[str, Any]) -> tuple[bool, str | None]:
        schema = self.schemas.get("signature_envelope")
        if not schema:
            return True, None
        try:
            jsonschema.Draft202012Validator(schema, registry=self.schema_registry).validate(
                envelope
            )
            return True, None
        except ValidationError as exc:
            return False, f"MALFORMED_ENVELOPE: {exc.message}"

    def _verify_envelope(
        self,
        envelope: dict[str, Any],
        requested_level: int,
        is_refusal: bool,
        inner_payload: dict[str, Any] | None = None,
    ) -> VerificationResult:
        now_ts = time.time()
        now_iso = self._get_iso_now()
        schema_valid, schema_error = self._validate_envelope_schema(envelope)
        if not schema_valid:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["MALFORMED_ENVELOPE"],
                [],
                now_iso,
                verified_keys=[],
                failure_details=schema_error,
            )
        # WVR-010: a valid signature proves only what the issuer signed. Refuse any
        # signing domain or schema version this verifier does not allowlist for this
        # payload type, before any field is read unguarded below.
        policy_failure = check_signing_policy(
            envelope.get("payload_type"),
            envelope.get("signing_domain"),
            envelope.get("payload_schema_version"),
        )
        if policy_failure is not None:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                [policy_failure],
                [],
                now_iso,
                verified_keys=[],
                failure_details=(
                    "Signing domain or payload schema version is not allowlisted for this "
                    "payload type."
                ),
            )
        registry_valid, registry_failure = validate_registry_freshness(self.registry, now_ts)
        if not registry_valid:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                [registry_failure or "REGISTRY_EXPIRED"],
                [],
                now_iso,
                verified_keys=[],
                failure_details="Key registry failed temporal validation.",
            )
        if envelope.get("payload_hash_alg") != "sha256":
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["UNSUPPORTED_ALGORITHM"],
                [],
                now_iso,
                verified_keys=[],
                failure_details=(
                    "Unsupported payload hash algorithm: "
                    f"{envelope.get('payload_hash_alg')}. Expected: sha256."
                ),
            )
        if inner_payload is not None:
            payload_valid, payload_failure = validate_payload_hash(
                inner_payload, envelope.get("payload_hash", "")
            )
            if not payload_valid:
                return VerificationResult(
                    False,
                    "SIGNATURE_VERIFICATION_FAILED",
                    [payload_failure or "PAYLOAD_HASH_MISMATCH"],
                    [],
                    now_iso,
                    verified_keys=[],
                    failure_details=(
                        "Cryptographic binding failed: computed payload hash does not "
                        "match envelope payload_hash."
                    ),
                )
        verified_issuers: list[str] = []
        verified_keys: list[str] = []
        verified_groups: set[str] = set()
        failure_codes: list[str] = []
        # Replay keys of blocks that passed every check. They are recorded only after the
        # whole envelope (every block, then quorum) has passed, so a refused envelope never
        # consumes a nonce. Otherwise anyone holding a signed envelope could append one junk
        # block, submit it, and burn the real signer's nonce.
        pending_replay_keys: list[str] = []
        signing_domain = envelope["signing_domain"]
        payload_type = envelope["payload_type"]
        payload_schema_version = envelope["payload_schema_version"]
        payload_hash = envelope["payload_hash"]
        replay_domain = envelope["replay_domain"]
        window_valid, cache_expiry = validate_time_window(
            replay_domain["valid_from"], replay_domain["valid_until"], now_ts=now_ts
        )
        if not window_valid or cache_expiry is None:
            return VerificationResult(
                False,
                "TIME_ATTESTATION_FAILED",
                ["TIME_WINDOW_INVALID"],
                [],
                now_iso,
                verified_keys=[],
                failure_details=(
                    "Replay domain time window is malformed, expired, or not yet valid."
                ),
            )
        for sig_block in envelope.get("signatures", []):
            issuer_id = sig_block["issuer_id"]
            key_id = sig_block["key_id"]
            nonce = sig_block["nonce_or_sequence"]
            issuer_record = self._issuers.get(f"{issuer_id}|{key_id}")
            if not issuer_record:
                failure_codes.append(
                    "UNKNOWN_ISSUER" if issuer_id not in self._issuer_ids else "UNKNOWN_KEY"
                )
                continue
            if issuer_record.get("status") == "REVOKED":
                failure_codes.append("KEY_REVOKED")
                continue
            if issuer_record.get("status") != "ACTIVE":
                failure_codes.append("KEY_NOT_ACTIVE")
                continue
            key_material_valid, key_material_failure = validate_key_material(issuer_record)
            if not key_material_valid:
                failure_codes.append(key_material_failure or "INVALID_KEY_ENCODING")
                continue
            lifecycle_valid, lifecycle_failure = validate_key_lifecycle(
                issuer_record, sig_block["signed_at"]
            )
            if not lifecycle_valid:
                failure_codes.append(lifecycle_failure or "KEY_EXPIRED")
                continue
            if sig_block.get("algorithm") != "ed25519":
                failure_codes.append("UNSUPPORTED_ALGORITHM")
                continue
            if sig_block.get("signature_encoding") != "base64url":
                failure_codes.append("INVALID_SIGNATURE")
                continue
            replay_key = generate_replay_key(
                issuer_id,
                key_id,
                nonce,
                payload_type,
                replay_domain["system_id"],
                replay_domain["scope_hash"],
            )
            if self.replay_cache.seen(replay_key, now=now_ts):
                failure_codes.append("REPLAY_DETECTED")
                continue
            signing_message = build_signing_object(
                signing_domain,
                payload_type,
                payload_schema_version,
                payload_hash,
                replay_domain,
                nonce,
            )
            if not verify_signature(
                issuer_record["public_key"], sig_block["signature"], signing_message
            ):
                failure_codes.append("INVALID_SIGNATURE")
                continue
            is_authorized, separation_group, role_failure = verify_role(
                issuer_record,
                self._roles,
                requested_level,
                is_refusal,
                replay_domain,
                inner_payload,
            )
            if not is_authorized:
                failure_codes.append(role_failure or "ISSUER_ROLE_UNAUTHORIZED")
                continue
            if replay_key in pending_replay_keys:
                failure_codes.append("REPLAY_DETECTED")
                continue
            pending_replay_keys.append(replay_key)
            verified_issuers.append(issuer_id)
            verified_keys.append(key_id)
            if separation_group:
                verified_groups.add(separation_group)
        if failure_codes:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                sorted(set(failure_codes)),
                verified_issuers,
                now_iso,
                verified_keys=verified_keys,
                failure_details="One or more signature blocks failed validation.",
            )
        if not verify_quorum(verified_groups, requested_level):
            return VerificationResult(
                False,
                "QUORUM_FAILED",
                ["INSUFFICIENT_QUORUM", "QUORUM_NOT_INDEPENDENT"],
                verified_issuers,
                now_iso,
                verified_keys=verified_keys,
                failure_details=(
                    "Insufficient independent organizational signatures for requested level."
                ),
            )
        # Every block and the quorum passed: consume the nonces now. A concurrent duplicate
        # that wins the race between seen() above and this point is still refused here.
        for replay_key in pending_replay_keys:
            if not self.replay_cache.check_and_record(
                replay_key, expires_at=cache_expiry, now=now_ts
            ):
                return VerificationResult(
                    False,
                    "SIGNATURE_VERIFICATION_FAILED",
                    ["REPLAY_DETECTED"],
                    verified_issuers,
                    now_iso,
                    verified_keys=verified_keys,
                    failure_details="A signature nonce was consumed concurrently.",
                )
        return VerificationResult(
            True,
            "REFUSAL_SIGNATURE_VALIDATED" if is_refusal else "TOKEN_SIGNATURE_VALIDATED",
            [],
            verified_issuers,
            now_iso,
            requested_level,
            verified_keys=verified_keys,
        )

    def verify_authority_token(
        self,
        envelope: dict[str, Any],
        requested_level: int,
        inner_payload: dict[str, Any] | None = None,
    ) -> VerificationResult:
        schema_valid, schema_error = self._validate_envelope_schema(envelope)
        if not schema_valid:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["MALFORMED_ENVELOPE"],
                [],
                self._get_iso_now(),
                verified_keys=[],
                failure_details=schema_error,
            )
        if envelope.get("payload_type") != "AUTHORITY_TOKEN":
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["SYSTEM_SCOPE_MISMATCH"],
                [],
                self._get_iso_now(),
                verified_keys=[],
            )
        return self._verify_envelope(envelope, requested_level, False, inner_payload)

    def verify_refusal_signal(
        self,
        envelope: dict[str, Any],
        requested_cap_level: int,
        inner_payload: dict[str, Any] | None = None,
    ) -> VerificationResult:
        schema_valid, schema_error = self._validate_envelope_schema(envelope)
        if not schema_valid:
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["MALFORMED_ENVELOPE"],
                [],
                self._get_iso_now(),
                verified_keys=[],
                failure_details=schema_error,
            )
        if envelope.get("payload_type") != "REFUSAL_SIGNAL":
            return VerificationResult(
                False,
                "SIGNATURE_VERIFICATION_FAILED",
                ["SYSTEM_SCOPE_MISMATCH"],
                [],
                self._get_iso_now(),
                verified_keys=[],
            )
        return self._verify_envelope(envelope, requested_cap_level, True, inner_payload)
