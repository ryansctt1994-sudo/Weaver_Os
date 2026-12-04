"""Adversarial probe of Weaver--Cathedral- core/authority/protected_commit.py (imported read-only).

Usage: python3 protected_commit_probe.py <Weaver--Cathedral- checkout> <scratch dir>

Each row: id, scenario, observed, safe expectation. Every case uses a fresh SQLite file in
<scratch dir>. Nothing in the checkout is written. See ../COUNTEREXAMPLES.md section 10.
"""

import importlib
import shutil
import sys
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

NOW = datetime(2026, 11, 29, 23, 0, tzinfo=timezone.utc)


def main(repo: str, scratch: str) -> None:
    sys.path.insert(0, repo)
    pc = importlib.import_module("core.authority.protected_commit")
    ed = importlib.import_module("cryptography.hazmat.primitives.asymmetric.ed25519")
    ser = importlib.import_module("cryptography.hazmat.primitives.serialization")
    key = ed.Ed25519PrivateKey.from_private_bytes(b"\x11" * 32)
    pub = key.public_key().public_bytes(ser.Encoding.Raw, ser.PublicFormat.Raw)
    root = Path(scratch)
    root.mkdir(parents=True, exist_ok=True)
    counter = [0]

    def owner(name: str) -> Any:
        path = root / f"{name}.sqlite"
        for suffix in ("", "-wal", "-shm"):
            Path(str(path) + suffix).unlink(missing_ok=True)
        return pc.ProtectedCounterOwner(path, owner_id="owner:counter",
                                        issuer_keys={"issuer:human": {"key:1": pub}})

    def proposal(op: str) -> dict[str, Any]:
        return {"schema_id": "cathedral.proposal.v1", "semantic_profile": "jcs.rfc8785",
                "environment_hash": "a" * 64, "operation_id": op, "resource_id": "counter:demo",
                "verb": "counter.increment", "typed_args": {"amount": 1}, "preconditions": {},
                "origin_metadata": {"source": "probe"}}

    def grant(prop: dict[str, Any], **kw: Any) -> dict[str, Any]:
        counter[0] += 1
        args: dict[str, Any] = dict(grant_id=f"grant-{counter[0]}", issuer_id="issuer:human",
                                    issuer_key_id="key:1", principal_id="principal:alice",
                                    owner_id="owner:counter", proposal=prop, policy_epoch=0,
                                    revocation_epoch=0, not_before=NOW - timedelta(minutes=1),
                                    expires_at=NOW + timedelta(minutes=5),
                                    nonce=f"nonce-{counter[0]:08d}")
        args.update(kw)
        return pc.issue_grant(key, **args)

    def commit(o: Any, prop: dict[str, Any], g: dict[str, Any], **kw: Any) -> str:
        args: dict[str, Any] = dict(now=NOW, current_policy_epoch=0, current_revocation_epoch=0)
        args.update(kw)
        try:
            r = o.commit_increment(prop, g, **args)
            return f"{r.get('status')} counter={o.get_counter('counter:demo')}"
        except pc.ProtectedCommitRejected as exc:
            return f"REJECTED {exc}"
        except Exception as exc:  # noqa: BLE001 - recording the outcome is the point
            return f"EXCEPTION {type(exc).__name__}"

    def row(cid: str, desc: str, observed: object, safe: object) -> None:
        print(f"{cid}\t{desc}\tobserved={observed}\tsafe_expectation={safe}")

    # A1 unauthorized principal admission: the owner keeps no principal registry.
    o = owner("a1")
    p = proposal("op-a1")
    row("A1", "grant names a principal the owner has never heard of",
        commit(o, p, grant(p, principal_id="principal:mallory-unregistered")),
        "REJECTED (principal not admitted)")

    # R1/R2 revocation is a caller-supplied integer.
    o = owner("r1")
    p = proposal("op-r1")
    row("R1", "grant at revocation_epoch 0; world has revoked (epoch 1); caller passes 0",
        commit(o, p, grant(p), current_revocation_epoch=0),
        "REJECTED (owner should hold the authoritative epoch)")
    o = owner("r2")
    p = proposal("op-r2")
    row("R2", "any caller passes revocation_epoch 1 for a valid epoch-0 grant "
        "(unauthenticated revoke)",
        commit(o, p, grant(p), current_revocation_epoch=1),
        "COMMITTED unless an authenticated revoker raised the epoch")

    # T1 caller-controlled time.
    o = owner("t1")
    p = proposal("op-t1")
    g = grant(p, not_before=NOW - timedelta(days=2), expires_at=NOW - timedelta(days=1))
    row("T1", "grant expired a day ago; caller passes now = inside the old window",
        commit(o, p, g, now=NOW - timedelta(days=1, hours=12)),
        "REJECTED (owner should read a trusted clock)")
    row("T1b", "same expired grant with the true now", commit(owner("t1b"), p, g), "REJECTED")

    # N1 duplicate nonces across grants.
    o = owner("n1")
    p1, p2 = proposal("op-n1a"), proposal("op-n1b")
    r1 = commit(o, p1, grant(p1, nonce="same-nonce-0001"))
    r2 = commit(o, p2, grant(p2, nonce="same-nonce-0001"))
    row("N1", "two grants, different ids, same nonce", f"{r1} | {r2}",
        "second REJECTED if the nonce is meant to be single-use")

    # G1 grant replay on a second operation.
    o = owner("g1")
    p1, p2 = proposal("op-g1a"), proposal("op-g1b")
    g = grant(p1)
    first = commit(o, p1, g)
    row("G1", "grant for op A reused for op B", f"{first} | {commit(o, p2, g)}", "second REJECTED")

    # D1/D2 stored-result disclosure through retries.
    o = owner("d1")
    p = proposal("op-d1")
    g = grant(p)
    commit(o, p, g)
    forged = dict(g)
    forged["signature"] = "00" * 64
    row("D1", "retry with the same grant_id but a forged (all-zero) signature",
        commit(o, p, forged), "REJECTED (authenticate before returning stored results)")
    forged2 = dict(g)
    forged2["principal_id"] = "principal:mallory"
    forged2["signature"] = "00" * 64
    row("D2", "retry as a different principal, forged signature",
        commit(o, p, forged2), "REJECTED")
    row("D3", "retry with the genuine grant after revocation (epoch 1)",
        commit(o, p, g, current_revocation_epoch=1), "REJECTED or no-effect result")

    # W1 whole-database rollback.
    o = owner("w1")
    p = proposal("op-w1")
    g = grant(p)
    db = root / "w1.sqlite"
    snap = root / "w1.snapshot"
    shutil.copy(db, snap)
    first = commit(o, p, g)
    for suffix in ("-wal", "-shm"):
        Path(str(db) + suffix).unlink(missing_ok=True)
    shutil.copy(snap, db)
    o2 = pc.ProtectedCounterOwner(db, owner_id="owner:counter",
                                  issuer_keys={"issuer:human": {"key:1": pub}})
    row("W1", "commit, restore the pre-commit DB file, replay the same grant",
        f"{first} | after restore: {commit(o2, p, g)}",
        "REJECTED (needs an external consumption witness)")

    # C1 concurrent admission of one grant from 8 threads.
    o = owner("c1")
    p = proposal("op-c1")
    g = grant(p)
    results: list[str] = []
    lock = threading.Lock()

    def worker() -> None:
        r = commit(o, p, g)
        with lock:
            results.append(r.split()[0])

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    row("C1", "8 threads commit the same grant+proposal",
        f"{sorted(results)} final_counter={o.get_counter('counter:demo')}",
        "exactly one effect (counter=1)")

    # E1 external-effect duplication: a second dispatch id after DISPATCHED.
    o = owner("e1")
    p = proposal("op-e1")
    r = o.commit_increment(p, grant(p), now=NOW, current_policy_epoch=0,
                           current_revocation_epoch=0)
    outbox = r.get("outbox_id")
    try:
        d1 = o.dispatch_external_effect(outbox, dispatch_id="dispatch-1", now=NOW)["status"]
    except Exception as exc:  # noqa: BLE001
        d1 = f"EXCEPTION {exc}"
    try:
        d2 = o.dispatch_external_effect(outbox, dispatch_id="dispatch-2", now=NOW)["status"]
    except pc.ProtectedCommitRejected as exc:
        d2 = f"REJECTED {exc}"
    except Exception as exc:  # noqa: BLE001
        d2 = f"EXCEPTION {type(exc).__name__}"
    row("E1", "dispatch once, then dispatch again with a new dispatch_id",
        f"{d1} | {d2}", "second REJECTED (one external dispatch per outbox)")

    row("O1", "python optimization flag active (asserts stripped)", sys.flags.optimize,
        "results identical with and without -O")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
