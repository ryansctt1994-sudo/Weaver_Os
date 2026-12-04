"""Read-only crosswalk diagnostics. No governance API or authority effect."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREFIX = "governance/consolidation-v0.1/"
CATALOG = PREFIX + "catalog.json"
STANDING = "PORTFOLIO_STATUS.md"
CROSSWALK = PREFIX + "cma-crosswalk.json"
LIMIT = 262144
SHA = re.compile(r"[0-9a-f]{40}")
IDENTIFIER = re.compile(r"[A-Z][A-Z0-9-]{0,79}")


class Refusal(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def require(ok, message, code="INVALID"):
    if not ok:
        raise Refusal(code, message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def invalid_constant(_value):
    raise Refusal("INVALID", "nonfinite JSON constant")


def parse(raw):
    require(len(raw) <= LIMIT, "input exceeds size limit")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                      parse_constant=invalid_constant)


def shape(obj, fields):
    require(type(obj) is dict and set(obj) == set(fields), "unexpected object fields")


def matches(pattern, value):
    return type(value) is str and pattern.fullmatch(value) is not None


def read_mapping(raw):
    doc = parse(raw)
    shape(doc, ("schema", "role", "canonical_source", "cma_source", "mappings"))
    require(doc["schema"] == "weaver-cma-crosswalk/0.2", "unsupported schema")
    require(doc["role"] == "NON_AUTHORITATIVE_MAPPING", "invalid mapping role")
    src = doc["canonical_source"]
    shape(src, ("repository", "commit", "catalog", "standing"))
    require(src["repository"] == "ryansctt1994-sudo/Weaver_Os", "wrong canonical repository")
    require(src["catalog"] == CATALOG and src["standing"] == STANDING, "wrong canonical path")
    require(matches(SHA, src["commit"]), "invalid canonical pin")
    cma = doc["cma_source"]
    shape(cma, ("repository", "commit", "path", "pull_request"))
    require(cma["repository"] == "ryansctt1994-sudo/Math_Build1994", "wrong CMA repository")
    require(cma["path"] == "CMA" and matches(SHA, cma["commit"]), "invalid CMA reference")
    require(type(cma["pull_request"]) is int and cma["pull_request"] > 0, "invalid PR reference")
    require(type(doc["mappings"]) is list and len(doc["mappings"]) <= 1024, "invalid mappings")
    seen = set()
    for row in doc["mappings"]:
        shape(row, ("family", "work_id"))
        require(matches(IDENTIFIER, row["family"]), "invalid family identifier")
        require(matches(IDENTIFIER, row["work_id"]), "invalid work identifier")
        require(row["family"] not in seen, "duplicate family")
        seen.add(row["family"])
    return doc


def coverage(doc, catalog_raw):
    catalog = parse(catalog_raw)
    require(type(catalog) is dict and type(catalog.get("candidates")) is list,
            "canonical catalog malformed", "BLOCKED")
    ids = set()
    for row in catalog["candidates"]:
        require(type(row) is dict and matches(IDENTIFIER, row.get("id")),
                "canonical family malformed", "BLOCKED")
        require(row["id"] not in ids, "duplicate canonical family", "BLOCKED")
        ids.add(row["id"])
    require(bool(ids), "canonical catalog empty", "BLOCKED")
    mapped = {row["family"] for row in doc["mappings"]}
    require(mapped <= ids, "unknown canonical family")
    return {"total": len(ids), "mapped": sorted(mapped), "unmapped": sorted(ids - mapped)}


def git(repo, *args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(repo), *args],
        stderr=subprocess.DEVNULL, timeout=10,
    )


def blob(repo, commit, path):
    spec = f"{commit}:{path}"
    require(git(repo, "cat-file", "-t", spec).strip() == b"blob",
            "canonical input is not a blob", "BLOCKED")
    size = int(git(repo, "cat-file", "-s", spec))
    require(0 <= size <= LIMIT, "canonical input exceeds size limit", "BLOCKED")
    raw = git(repo, "cat-file", "blob", spec)
    require(len(raw) == size, "canonical blob size changed", "BLOCKED")
    return raw


def evaluate(repo):
    # Read one committed snapshot, not mutable working-tree files. No fetch or write.
    head = git(repo, "rev-parse", "HEAD").decode("ascii").strip()
    require(matches(SHA, head), "unavailable evaluated commit", "BLOCKED")
    doc = read_mapping(blob(repo, head, CROSSWALK))
    pin = doc["canonical_source"]["commit"]
    require(git(repo, "cat-file", "-t", pin).strip() == b"commit",
            "canonical pin is not a commit", "BLOCKED")
    try:
        git(repo, "merge-base", "--is-ancestor", pin, head)
    except subprocess.CalledProcessError as exc:
        raise Refusal("BLOCKED", "canonical reference is not an available ancestor") from exc
    catalog = blob(repo, pin, CATALOG)
    for path in (CATALOG, STANDING):
        require(blob(repo, head, path) == blob(repo, pin, path),
                "canonical input differs from referenced revision", "STALE")
    result = coverage(doc, catalog)
    return {"diagnostic": "CONSISTENT_MAPPING", "scope": "EVALUATED_CHECKOUT_ONLY",
            "reference_commit": pin, "evaluated_commit": head, **result}


def main():
    try:
        result = evaluate(ROOT)
    except Refusal as exc:
        print(json.dumps({"diagnostic": exc.code, "detail": str(exc)}))
        return 1 if exc.code == "INVALID" else 2
    except (OSError, subprocess.SubprocessError, UnicodeError, ValueError, RecursionError):
        print(json.dumps({"diagnostic": "BLOCKED", "detail": "unavailable or malformed input"}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
