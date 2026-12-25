"""Chain positions must be exact integers: 1.0 and True are not index 1."""

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from triadic_controls.ledger import (
    GENESIS_PREV_HASH,
    LedgerChainError,
    LedgerValidationError,
    TriadLedger,
    compute_event_hash,
    verify_chain,
)


def make_event(key, index, prev):
    public = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
    event = {
        "index": index,
        "timestamp": "2026-12-25T00:00:00Z",
        "event_type": "proposal",
        "actor": "test-operator",
        "public_key": public.hex(),
        "payload": {"value": 1},
        "prev_hash": prev,
        "policy_version": "test-v1",
    }
    event["event_hash"] = compute_event_hash(event)
    event["signature"] = key.sign(event["event_hash"].encode()).hex()
    return event


@pytest.mark.parametrize("alias", [1.0, True, -1, "1", None, [1], {"i": 1}, 2**63])
def test_append_rejects_non_int_index(tmp_path, alias):
    key = Ed25519PrivateKey.generate()
    ledger = TriadLedger(tmp_path / "ledger.jsonl")
    first = ledger.append_event(make_event(key, 0, GENESIS_PREV_HASH))
    before = ledger.path.read_bytes()
    with pytest.raises(LedgerChainError, match="event index mismatch"):
        ledger.append_event(make_event(key, alias, first["event_hash"]))
    assert ledger.path.read_bytes() == before


@pytest.mark.parametrize("alias", [0.0, -0.0, False, -1, "0", None])
def test_verify_chain_rejects_non_int_index(alias):
    # The schema already refused False, -1, "0" and None; 0.0 and -0.0 passed before this fix.
    key = Ed25519PrivateKey.generate()
    with pytest.raises(LedgerValidationError):
        verify_chain([make_event(key, alias, GENESIS_PREV_HASH)])


def test_integer_index_still_accepted(tmp_path):
    key = Ed25519PrivateKey.generate()
    ledger = TriadLedger(tmp_path / "ledger.jsonl")
    first = ledger.append_event(make_event(key, 0, GENESIS_PREV_HASH))
    ledger.append_event(make_event(key, 1, first["event_hash"]))
    assert [e["index"] for e in ledger.load_events()] == [0, 1]


def test_loaded_float_index_ledger_is_refused(tmp_path):
    """A ledger written before the fix with index 1.0 no longer loads."""
    import json

    key = Ed25519PrivateKey.generate()
    first = make_event(key, 0, GENESIS_PREV_HASH)
    second = make_event(key, 1.0, first["event_hash"])
    path = tmp_path / "ledger.jsonl"
    lines = [json.dumps(e, sort_keys=True, separators=(",", ":")) for e in (first, second)]
    path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
    with pytest.raises(LedgerChainError, match="event index mismatch"):
        TriadLedger(path).load_events()
