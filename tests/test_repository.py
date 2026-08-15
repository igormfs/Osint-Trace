from pathlib import Path

from osint_trace.core.case import Investigation
from osint_trace.core.evidence import Evidence
from osint_trace.core.models import Target, TargetType
from osint_trace.core.repository import CaseRepository


def create_investigation():
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    investigation = Investigation(
        case_id="CASE-2026-0004",
        target=target,
    )

    evidence = Evidence(
        evidence_id="EV-0001",
        evidence_type="DNS_A",
        source="DNS",
        value="93.184.216.34",
    )

    evidence.seal()

    investigation.add_evidence(evidence)
    investigation.close()

    return investigation


def test_repository_saves_investigation(
    tmp_path: Path,
):
    investigation = create_investigation()

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    case_path = repository.save(
        investigation
    )

    assert case_path.exists()
    assert (case_path / "case.json").exists()
    assert (
        case_path
        / "evidence"
        / "EV-0001.json"
    ).exists()


def test_repository_lists_cases(
    tmp_path: Path,
):
    investigation = create_investigation()

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    repository.save(investigation)

    cases = repository.list_cases()

    assert cases == ["CASE-2026-0004"]


def test_repository_loads_case(
    tmp_path: Path,
):
    investigation = create_investigation()

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    repository.save(investigation)

    case = repository.load_case(
        "CASE-2026-0004"
    )

    assert case["case_id"] == "CASE-2026-0004"
    assert case["target"]["value"] == "example.com"


def test_repository_lists_evidence(
    tmp_path: Path,
):
    investigation = create_investigation()

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    repository.save(investigation)

    evidence = repository.list_evidence(
        "CASE-2026-0004"
    )

    assert len(evidence) == 1
    assert evidence[0]["evidence_id"] == "EV-0001"
def test_repository_verifies_evidence_integrity(
    tmp_path: Path,
):
    investigation = create_investigation()

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    repository.save(investigation)

    results = repository.verify_evidence_integrity(
        "CASE-2026-0004"
    )

    assert len(results) == 1
    assert results[0]["evidence_id"] == "EV-0001"
    assert results[0]["status"] == "INTACT"
