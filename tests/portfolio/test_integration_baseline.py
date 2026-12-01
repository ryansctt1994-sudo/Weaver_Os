"""Baseline manifest checks; not end-to-end acceptance or release authorization."""
import hashlib
import json
import re
from pathlib import Path

import pytest
from weaver_contracts.canonical import CanonicalizationError, canonicalize, parse_strict, sha256_hex

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = json.loads((ROOT / "docs/portfolio/integration-baseline.json").read_text())
SPEC = MANIFEST["contracts"]["canonical"]
RAW = (ROOT / SPEC["path"]).read_bytes()
VECTORS = json.loads(RAW)


def test_baseline_is_pinned_and_not_authority():
    assert MANIFEST["status"] == "proposal_not_release"
    assert MANIFEST["production_authorized"] is False
    repos = MANIFEST["components"]
    assert len({r["repository"] for r in repos}) == len(repos)
    assert all(re.fullmatch(r"[0-9a-f]{40}", r["commit"]) for r in repos)
    weaver = next(r for r in repos if r["repository"].endswith("/Weaver_Os"))
    assert SPEC["commit"] == weaver["commit"]
    blob = b"blob " + str(len(RAW)).encode() + b"\0" + RAW
    assert hashlib.sha1(blob).hexdigest() == SPEC["git_blob_sha1"]
    assert len(VECTORS["valid"]) == SPEC["valid_vectors"]
    assert len(VECTORS["reject"]) == SPEC["reject_vectors"]


@pytest.mark.parametrize("vector", VECTORS["valid"], ids=lambda v: v["id"])
def test_canonical_vector(vector):
    value = parse_strict(vector["input"].encode("utf-8"))
    assert canonicalize(value) == vector["canonical"].encode("utf-8")
    assert sha256_hex(value) == vector["sha256"]


@pytest.mark.parametrize("vector", VECTORS["reject"], ids=lambda v: v["id"])
def test_reject_vector(vector):
    with pytest.raises(CanonicalizationError):
        parse_strict(bytes.fromhex(vector["input_hex"]))
