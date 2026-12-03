"""Candidate-plan consistency only; never grants authority or validates runtime."""
import copy
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PLAN = json.loads((ROOT / "docs/portfolio/consolidation-plan.json").read_text())
BASE = json.loads((ROOT / "docs/portfolio/integration-baseline.json").read_text())
EXPECTED = {
    "ryansctt1994-sudo/Weaver_Os": [
        "08161b29285a2731558ac146a7ce99a200401ff4",
        "canonical_core",
        "retain"
    ],
    "ryansctt1994-sudo/Weaver--Cathedral-": [
        "c78b90b098085b97baeecdb2cf5058b67d5836b5",
        "protected_execution",
        "evaluate_adapter"
    ],
    "ryansctt1994-sudo/Lumen": [
        "9cb65a8422af4074fb7c9c3b38e4d7cd539c3cc0",
        "observability",
        "extract_read_only_projection"
    ],
    "ryansctt1994-sudo/Lumen-Nexus": [
        "cbc9b34da167406ecb96070c95e2a0e7508e46e6",
        "promotion_assurance",
        "reconcile_existing_contract"
    ],
    "ryansctt1994-sudo/zorel-kernel": [
        "be1e54bfa6b08f5212e2df08241239eaefe210b9",
        "provenance",
        "preserve_legacy_receipt"
    ],
    "ryansctt1994-sudo/Delta-717": [
        "fdc2df2b00968e76b5d11cd365b9cae532105f12",
        "advisory_monitoring",
        "evaluate_extraction"
    ],
    "ryansctt1994-sudo/cathedral-verified": [
        "1c4181714b48dd9d9616a0bebbb4fef8532deff8",
        "verification_controls",
        "qualify_separately"
    ],
    "ryansctt1994-sudo/Pandora": [
        "7cdf657712d4adad375a1b15e255446f4287d2b6",
        "executor_reference",
        "compare_not_import"
    ],
    "ryansctt1994-sudo/introspection-twin": [
        "74fb628459a98db44364b05d92539afd1efc8364",
        "formal_admission",
        "retain_external_assurance"
    ],
    "ryansctt1994-sudo/Assurance-Lab": [
        "01ccc917e6fe9184e06ea1488983b4a0092d5812",
        "finite_model_assurance",
        "retain_external_assurance"
    ]
}
DEPENDENCIES = {
    "C01": [],
    "C02": [
        "C01"
    ],
    "C03": [
        "C02"
    ],
    "C04": [
        "C01"
    ],
    "C05": [
        "C02",
        "C03"
    ],
    "C06": [
        "C03",
        "C04"
    ],
    "C07": [
        "C04",
        "C05",
        "C06"
    ],
    "C08": [
        "C07"
    ],
    "C09": [
        "C08"
    ]
}


def validate_candidate(plan):
    assert plan["schema"] == "weaver.consolidation-plan/v1"
    assert plan["id"] == "WN-CONSOLIDATION-001"
    assert plan["status"] == "candidate_unratified"
    assert plan["source_baseline"] == "43954c23d1a1bd9e23bd3ad2dd6b84d4ad696107"
    assert plan["standing"] == {
        "evidence": "E2", "witness": "W0", "operations": "O0",
        "hold": True, "production_authorized": False,
    }
    assert plan["standing"]["hold"] is True
    assert plan["standing"]["production_authorized"] is False
    assert plan["linkage_owner"] == "weaver_runtime.ledger.ReceiptLedger"
    assert plan["canonical_profile"] == BASE["contracts"]["canonical"]["id"]
    assert plan["legacy_receipts"] == "preserve_original_bytes_and_profile"
    components = plan["components"]
    assert len(components) == len(EXPECTED)
    actual = {}
    for component in components:
        repo = component["repository"]
        assert repo not in actual
        assert re.fullmatch(r"[0-9a-f]{40}", component["commit"])
        actual[repo] = [
            component["commit"], component["role"], component["disposition"],
        ]
        assert component["reference"]
    assert actual == EXPECTED
    for component in BASE["components"]:
        repo = component["repository"]
        if repo in actual:
            assert actual[repo][0] == component["commit"]
    assert set(plan["external_projects"]) == {
        "OpenShell", "T81 Foundation", "Quillan", "OpenMythos",
    }
    assert len(plan["external_projects"]) == 4
    gates = plan["gates"]
    assert len(gates) == len(DEPENDENCIES)
    seen = set()
    for gate in gates:
        assert gate["id"] not in seen
        assert gate["requires"] == DEPENDENCIES[gate["id"]]
        assert set(gate["requires"]) <= seen
        assert gate["status"] == "OPEN"
        assert gate["receipt"] is None
        assert gate["obligation"]
        seen.add(gate["id"])
    assert seen == set(DEPENDENCIES)


def test_candidate_manifest():
    validate_candidate(PLAN)


@pytest.mark.parametrize("mutation", [
    "promotion", "owner", "historical_rehash", "duplicate_component",
    "changed_pin", "removed_external", "gate_closed", "receipt_fabricated",
    "dependency_removed", "gate_missing",
])
def test_candidate_mutation_refused(mutation):
    plan = copy.deepcopy(PLAN)
    if mutation == "promotion":
        plan["standing"]["production_authorized"] = True
    elif mutation == "owner":
        plan["linkage_owner"] = "lumen.chronicle"
    elif mutation == "historical_rehash":
        plan["legacy_receipts"] = "rehash"
    elif mutation == "duplicate_component":
        plan["components"][-1] = plan["components"][0]
    elif mutation == "changed_pin":
        plan["components"][0]["commit"] = "0" * 40
    elif mutation == "removed_external":
        plan["external_projects"].remove("T81 Foundation")
    elif mutation == "gate_closed":
        plan["gates"][0]["status"] = "PASS"
    elif mutation == "receipt_fabricated":
        plan["gates"][0]["receipt"] = "unverified"
    elif mutation == "dependency_removed":
        plan["gates"][-1]["requires"] = []
    elif mutation == "gate_missing":
        plan["gates"].pop()
    else:
        pytest.fail("unknown mutation")
    with pytest.raises(AssertionError):
        validate_candidate(plan)
