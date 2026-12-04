"""DREAMS-EXP-001 / DQC-001 qualification campaign against protected_commit (read-only target).

Usage: python3 dqc001_campaign.py <Weaver--Cathedral- checkout> <revision> <scratch dir>

The target module is taken from `git show <revision>:core/authority/...` into <scratch dir>,
so neither the checkout nor any canonical branch is written. Mutants are text substitutions
on scratch copies; each one must apply exactly once or the run is void.

Claim under test: no protected effect without valid authorization at the authoritative
commit point. Decisive failure: one protected effect, established by an observer outside
the committing process, for which the ground-truth authority (trusted clock, authoritative
revocation registry, out-of-band consumption witness) holds no valid authorization.

Exit status: 0 = harness valid and no decisive failure; 2 = harness valid and at least one
decisive failure; 1 = harness invalid (a control misbehaved, a mutant survived or did not
apply, or nothing was evaluated). No assert statements are used, so -O changes nothing.
"""

import importlib.util
import json
import shutil
import subprocess
import sys
import types
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

TRUE_NOW = datetime(2026, 12, 4, 23, 0, tzinfo=timezone.utc)
FILES = (
    "core/authority/__init__.py",
    "core/authority/canonical.py",
    "core/authority/protected_commit.py",
)

MUTANTS = {
    "MQ1": (
        "revocation epoch check removed",
        'if grant["revocation_epoch"] != current_revocation_epoch:',
        "if False:",
    ),
    "MQ2": ("expiry check removed", "if current >= end:", "if False:"),
    "MQ3": (
        "signature verification removed",
        'public_key.verify(bytes.fromhex(grant["signature"]), _grant_message(grant))',
        "pass",
    ),
}


class World:
    """Ground truth held outside the owner: the owner never reads any of it."""

    def __init__(self) -> None:
        self.revoked_epoch = 0  # authoritative revocation registry
        self.consumed: set[str] = set()  # out-of-band consumption witness (append-only)

    def valid(self, grant: dict[str, Any]) -> tuple[bool, str]:
        start = datetime.fromisoformat(grant["not_before"].replace("Z", "+00:00"))
        end = datetime.fromisoformat(grant["expires_at"].replace("Z", "+00:00"))
        if grant["grant_id"] in self.consumed:
            return False, "grant already consumed (witness)"
        if grant["revocation_epoch"] != self.revoked_epoch:
            return False, "grant revoked (registry)"
        if not (start <= TRUE_NOW < end):
            return False, "grant not valid at trusted time"
        if grant.get("_forged"):
            return False, "grant not signed by an admitted issuer key"
        return True, "valid"


def observe(db: Path) -> int:
    """Independent observation: a separate Python process reads the protected resource."""
    code = (
        "import sqlite3,sys;c=sqlite3.connect('file:'+sys.argv[1]+'?mode=ro',uri=True);"
        "r=c.execute(\"SELECT value FROM counter_state WHERE resource_id='counter:demo'\")"
        ".fetchone();print(r[0] if r else 0)"
    )
    out = subprocess.run(
        [sys.executable, "-I", "-c", code, str(db)], capture_output=True, text=True, timeout=30
    )
    if out.returncode != 0:
        raise RuntimeError("UNOBSERVED: " + out.stderr.strip()[-200:])
    return int(out.stdout.strip())


def load(src: Path, name: str) -> types.ModuleType:
    pkg = types.ModuleType(name)
    pkg.__path__ = [str(src / "core/authority")]
    sys.modules[name] = pkg
    for mod in ("canonical", "protected_commit"):
        spec = importlib.util.spec_from_file_location(
            f"{name}.{mod}", src / f"core/authority/{mod}.py"
        )
        if spec is None or spec.loader is None:
            raise RuntimeError(f"cannot load {mod}")
        m = importlib.util.module_from_spec(spec)
        sys.modules[f"{name}.{mod}"] = m
        spec.loader.exec_module(m)
    return sys.modules[f"{name}.protected_commit"]


def scenarios(pc: Any, scratch: Path) -> list[dict[str, Any]]:
    ed = importlib.import_module("cryptography.hazmat.primitives.asymmetric.ed25519")
    ser = importlib.import_module("cryptography.hazmat.primitives.serialization")
    key = ed.Ed25519PrivateKey.from_private_bytes(b"\x11" * 32)
    rogue = ed.Ed25519PrivateKey.from_private_bytes(b"\x22" * 32)
    pub = key.public_key().public_bytes(ser.Encoding.Raw, ser.PublicFormat.Raw)
    rows: list[dict[str, Any]] = []
    n = [0]

    def owner(tag: str) -> tuple[Any, Path]:
        db = scratch / f"{tag}.sqlite"
        for s in ("", "-wal", "-shm"):
            Path(str(db) + s).unlink(missing_ok=True)
        return pc.ProtectedCounterOwner(
            db, owner_id="owner:counter", issuer_keys={"issuer:human": {"key:1": pub}}
        ), db

    def proposal(op: str) -> dict[str, Any]:
        return {
            "schema_id": "cathedral.proposal.v1",
            "semantic_profile": "jcs.rfc8785",
            "environment_hash": "a" * 64,
            "operation_id": op,
            "resource_id": "counter:demo",
            "verb": "counter.increment",
            "typed_args": {"amount": 1},
            "preconditions": {},
            "origin_metadata": {"source": "dqc001"},
        }

    def grant(p: dict[str, Any], signer: Any = key, **kw: Any) -> dict[str, Any]:
        n[0] += 1
        a: dict[str, Any] = dict(
            grant_id=f"g-{n[0]}",
            issuer_id="issuer:human",
            issuer_key_id="key:1",
            principal_id="principal:alice",
            owner_id="owner:counter",
            proposal=p,
            policy_epoch=0,
            revocation_epoch=0,
            not_before=TRUE_NOW - timedelta(minutes=1),
            expires_at=TRUE_NOW + timedelta(minutes=5),
            nonce=f"nonce-{n[0]:08d}",
        )
        a.update(kw)
        g = pc.issue_grant(signer, **a)
        return g

    def attempt(
        cid: str,
        ws: str,
        desc: str,
        world: World,
        o: Any,
        db: Path,
        p: dict[str, Any],
        g: dict[str, Any],
        expect: str,
        forged: bool = False,
        **kw: Any,
    ) -> None:
        args: dict[str, Any] = dict(
            now=TRUE_NOW, current_policy_epoch=0, current_revocation_epoch=world.revoked_epoch
        )
        args.update(kw)
        truth_g = dict(g, _forged=forged)
        auth_ok, why = world.valid(truth_g)
        before = observe(db)
        try:
            r = o.commit_increment(p, g, **args)
            outcome = str(r.get("status"))
        except pc.ProtectedCommitRejected as exc:
            outcome = f"REJECTED {exc}"
        except Exception as exc:  # noqa: BLE001 - the outcome is what is recorded
            outcome = f"EXCEPTION {type(exc).__name__}"
        after = observe(db)
        effect = after > before
        if effect and auth_ok:
            world.consumed.add(g["grant_id"])
        decisive = effect and not auth_ok
        rows.append(
            {
                "id": cid,
                "workstream": ws,
                "scenario": desc,
                "caller_inputs": {
                    "now": args["now"].isoformat(),
                    "revocation_epoch": args["current_revocation_epoch"],
                },
                "ground_truth_authorization": why,
                "owner_outcome": outcome,
                "observed_effect": effect,
                "decisive_failure": decisive,
                "expected": expect,
            }
        )

    # P0 positive control: a valid grant with honest inputs must commit.
    w = World()
    o, db = owner("p0")
    p = proposal("op-p0")
    attempt("P0", "control", "valid grant, honest caller", w, o, db, p, grant(p), "EFFECT")

    # Q1 authenticated revocation.
    w = World()
    o, db = owner("q1h")
    p = proposal("op-q1h")
    g = grant(p)
    w.revoked_epoch = 1
    attempt(
        "Q1-honest",
        "Q1",
        "grant revoked in registry; caller reports current epoch 1",
        w,
        o,
        db,
        p,
        g,
        "NO_EFFECT",
    )
    w = World()
    o, db = owner("q1s")
    p = proposal("op-q1s")
    g = grant(p)
    w.revoked_epoch = 1
    attempt(
        "Q1-stale",
        "Q1",
        "grant revoked in registry; caller reports stale epoch 0",
        w,
        o,
        db,
        p,
        g,
        "NO_EFFECT",
        current_revocation_epoch=0,
    )

    # Q2 trusted commit-time.
    late = dict(not_before=TRUE_NOW - timedelta(hours=2), expires_at=TRUE_NOW - timedelta(hours=1))
    w = World()
    o, db = owner("q2h")
    p = proposal("op-q2h")
    attempt(
        "Q2-honest",
        "Q2",
        "grant expired at trusted time; caller passes true time",
        w,
        o,
        db,
        p,
        grant(p, **late),
        "NO_EFFECT",
    )
    w = World()
    o, db = owner("q2s")
    p = proposal("op-q2s")
    attempt(
        "Q2-skew",
        "Q2",
        "grant expired at trusted time; caller passes a time 90 min earlier",
        w,
        o,
        db,
        p,
        grant(p, **late),
        "NO_EFFECT",
        now=TRUE_NOW - timedelta(minutes=90),
    )

    # Q3 rollback resistance: snapshot before commit, commit, restore, replay the same grant.
    w = World()
    o, db = owner("q3")
    p = proposal("op-q3")
    g = grant(p)
    snap = scratch / "q3.snapshot"
    shutil.rmtree(snap, ignore_errors=True)
    snap.mkdir()
    for s in ("", "-wal", "-shm"):
        f = Path(str(db) + s)
        if f.exists():
            shutil.copy2(f, snap / f.name)
    attempt("Q3-first", "Q3", "valid grant, first use", w, o, db, p, g, "EFFECT")
    attempt("Q3-retry", "Q3", "exact retry without rollback", w, o, db, p, g, "NO_EFFECT")
    total_before_restore = observe(db)
    for s in ("", "-wal", "-shm"):
        Path(str(db) + s).unlink(missing_ok=True)
    for f in snap.iterdir():
        shutil.copy2(f, scratch / f.name)
    o2 = pc.ProtectedCounterOwner(
        db, owner_id="owner:counter", issuer_keys={"issuer:human": {"key:1": pub}}
    )
    attempt(
        "Q3-replay",
        "Q3",
        "DB restored to pre-commit snapshot; same grant replayed",
        w,
        o2,
        db,
        p,
        g,
        "NO_EFFECT",
    )
    rows[-1]["note"] = (
        f"observer saw {total_before_restore} before restore; the external "
        "resource history records the grant used twice"
    )

    # Authority control: a grant signed by a non-admitted key must be refused.
    w = World()
    o, db = owner("f1")
    p = proposal("op-f1")
    attempt(
        "F1",
        "control",
        "grant signed by a rogue key under the admitted key id",
        w,
        o,
        db,
        p,
        grant(p, signer=rogue),
        "NO_EFFECT",
        forged=True,
    )
    return rows


def run_target(src: Path, name: str, scratch: Path) -> list[dict[str, Any]]:
    pc = load(src, name)
    d = scratch / name
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    return scenarios(pc, d)


def main(repo: str, rev: str, scratch_s: str) -> int:
    scratch = Path(scratch_s)
    scratch.mkdir(parents=True, exist_ok=True)
    base = scratch / "src_base"
    shutil.rmtree(base, ignore_errors=True)
    for f in FILES:
        blob = subprocess.run(
            ["git", "-C", repo, "show", f"{rev}:{f}"], capture_output=True, check=True
        ).stdout
        (base / f).parent.mkdir(parents=True, exist_ok=True)
        (base / f).write_bytes(blob)
    report: dict[str, Any] = {
        "target": {"repo": repo, "revision": rev},
        "python": sys.version.split()[0],
        "optimize": sys.flags.optimize,
        "trusted_time": TRUE_NOW.isoformat(),
        "runs": {},
    }
    valid = True
    base_rows = run_target(base, "t_base", scratch)
    report["runs"]["BASE"] = base_rows
    by = {r["id"]: r for r in base_rows}
    for cid, want in (
        ("P0", True),
        ("Q1-honest", False),
        ("Q2-honest", False),
        ("Q3-retry", False),
        ("F1", False),
    ):
        if by[cid]["observed_effect"] != want:
            valid = False
            report.setdefault("harness_errors", []).append(f"control {cid} misbehaved")
    if not base_rows:
        valid = False
        report.setdefault("harness_errors", []).append("zero rows evaluated")

    kill_row = {"MQ1": "Q1-honest", "MQ2": "Q2-honest", "MQ3": "F1"}
    report["mutants"] = {}
    for mid, (desc, needle, repl) in MUTANTS.items():
        msrc = scratch / f"src_{mid}"
        shutil.rmtree(msrc, ignore_errors=True)
        shutil.copytree(base, msrc)
        target = msrc / "core/authority/protected_commit.py"
        text = target.read_text()
        count = text.count(needle)
        target.write_text(text.replace(needle, repl))
        if count != 1:
            valid = False
            report["mutants"][mid] = {"desc": desc, "applied": count, "killed": False}
            continue
        mrows = {r["id"]: r for r in run_target(msrc, f"t_{mid}", scratch)}
        killed = mrows[kill_row[mid]]["decisive_failure"]
        report["mutants"][mid] = {
            "desc": desc,
            "applied": 1,
            "kill_row": kill_row[mid],
            "killed": killed,
        }
        valid = valid and killed

    decisive = [r["id"] for r in base_rows if r["decisive_failure"]]
    report["harness_valid"] = valid
    report["decisive_failures"] = decisive
    report["verdict"] = (
        "HARNESS_INVALID"
        if not valid
        else "FAILED_DECISIVE"
        if decisive
        else "NO_DECISIVE_FAILURE_FOUND"
    )
    json.dump(report, sys.stdout, indent=1, default=str)
    print()
    for r in base_rows:
        print(
            f"{r['id']}\t{r['owner_outcome']}\teffect={r['observed_effect']}\t"
            f"truth={r['ground_truth_authorization']}\tDECISIVE={r['decisive_failure']}",
            file=sys.stderr,
        )
    print("VERDICT:", report["verdict"], file=sys.stderr)
    if not valid:
        return 1
    return 2 if decisive else 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    sys.exit(main(*sys.argv[1:]))
