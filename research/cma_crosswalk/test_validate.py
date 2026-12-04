"""Tests for the diagnostic only; no authority qualification implied."""
import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import validate


def encode(value):
    return json.dumps(value).encode()


def sample(pin="a" * 40):
    return {
        "schema": "weaver-cma-crosswalk/0.2",
        "role": "NON_AUTHORITATIVE_MAPPING",
        "canonical_source": {
            "repository": "ryansctt1994-sudo/Weaver_Os",
            "commit": pin, "catalog": validate.CATALOG, "standing": validate.STANDING,
        },
        "cma_source": {"repository": "ryansctt1994-sudo/Math_Build1994",
                       "commit": "b" * 40, "path": "CMA", "pull_request": 10},
        "mappings": [{"family": "ONE", "work_id": "CMA-ADV-001"}],
    }


CAT = {"candidates": [{"id": "ONE"}, {"id": "TWO"}]}


class MappingTests(unittest.TestCase):
    def test_derived_coverage(self):
        doc = validate.read_mapping(encode(sample()))
        self.assertEqual(validate.coverage(doc, encode(CAT)),
                         {"total": 2, "mapped": ["ONE"], "unmapped": ["TWO"]})

    def test_forbidden_authority_fields(self):
        for field, value in (("authority", "O0"), ("authorization", "HOLD"),
                             ("production", "PROHIBITED"), ("standing", "E4"),
                             ("coverage", {"total": 1}), ("event_count", 0)):
            with self.subTest(field=field), self.assertRaises(validate.Refusal):
                validate.read_mapping(encode({**sample(), field: value}))

    def test_owner_override(self):
        doc = sample()
        doc["mappings"][0]["owner"] = "untrusted"
        with self.assertRaises(validate.Refusal):
            validate.read_mapping(encode(doc))

    def test_dangling_reference(self):
        doc = sample()
        doc["mappings"][0]["family"] = "UNKNOWN"
        with self.assertRaises(validate.Refusal):
            validate.coverage(validate.read_mapping(encode(doc)), encode(CAT))

    def test_duplicate_family(self):
        doc = sample()
        doc["mappings"].append(copy.deepcopy(doc["mappings"][0]))
        with self.assertRaises(validate.Refusal):
            validate.read_mapping(encode(doc))

    def test_duplicate_and_nonfinite_json(self):
        for raw in (b'{"x":1,"x":2}', b'{"x":NaN}', b" " * (validate.LIMIT + 1)):
            with self.subTest(raw=raw[:20]), self.assertRaises(validate.Refusal):
                validate.parse(raw)

    def test_wrong_paths_and_pin(self):
        for field, value in (("catalog", "../catalog.json"), ("standing", "other.md"),
                             ("commit", "main"), ("repository", "elsewhere/repo")):
            doc = sample()
            doc["canonical_source"][field] = value
            with self.subTest(field=field), self.assertRaises(validate.Refusal):
                validate.read_mapping(encode(doc))

    def test_no_self_promotion(self):
        doc = sample()
        doc["role"] = "CANONICAL"
        with self.assertRaises(validate.Refusal):
            validate.read_mapping(encode(doc))

    def test_duplicate_canonical_family(self):
        with self.assertRaises(validate.Refusal):
            validate.coverage(sample(), encode({"candidates": [{"id": "ONE"}] * 2}))

    def test_missing_catalog_is_blocked(self):
        with self.assertRaises(validate.Refusal) as caught:
            validate.coverage(sample(), b"{}")
        self.assertEqual(caught.exception.code, "BLOCKED")


class GitSnapshotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.invalid")
        self.write(validate.CATALOG, encode(CAT))
        self.write(validate.STANDING, b"canonical standing\n")
        self.commit()
        self.pin = self.git("rev-parse", "HEAD").decode().strip()
        self.write(validate.CROSSWALK, encode(sample(self.pin)))
        self.commit()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.root), *args], stderr=subprocess.DEVNULL,
        )

    def write(self, name, raw):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")

    def test_pinned_snapshot_and_worktree_edits(self):
        first = validate.evaluate(self.root)
        self.write(validate.CATALOG, b"poisoned uncommitted catalog")
        self.assertEqual(first, validate.evaluate(self.root))
        self.assertEqual(first["unmapped"], ["TWO"])

    def test_stale_catalog(self):
        self.write(validate.CATALOG, encode({"candidates": [{"id": "ONE"}]}))
        self.commit()
        with self.assertRaises(validate.Refusal) as caught:
            validate.evaluate(self.root)
        self.assertEqual(caught.exception.code, "STALE")

    def test_stale_standing(self):
        self.write(validate.STANDING, b"changed standing\n")
        self.commit()
        with self.assertRaises(validate.Refusal) as caught:
            validate.evaluate(self.root)
        self.assertEqual(caught.exception.code, "STALE")

    def test_missing_pin(self):
        self.write(validate.CROSSWALK, encode(sample("f" * 40)))
        self.commit()
        with self.assertRaises(subprocess.CalledProcessError):
            validate.evaluate(self.root)


if __name__ == "__main__":
    unittest.main()
