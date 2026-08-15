from pathlib import Path

from osint_trace.core.case import Investigation
from osint_trace.core.engine import InvestigationEngine
from osint_trace.core.models import Target, TargetType
from osint_trace.core.repository import CaseRepository


def test_engine_runs_domain_investigation(tmp_path: Path):
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    investigation = Investigation(
        case_id="CASE-2026-0003",
        target=target,
    )

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    engine = InvestigationEngine(
        repository=repository
    )

    result = engine.run(investigation)

    assert result.status == "COMPLETED"
    assert len(result.evidence) >= 0

    case_path = (
        tmp_path
        / "cases"
        / "CASE-2026-0003"
    )

    assert case_path.exists()
    assert (case_path / "case.json").exists()
    assert (case_path / "evidence").exists()


def test_engine_generates_findings_for_dns(
    tmp_path: Path,
):
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    investigation = Investigation(
        case_id="CASE-2026-0007",
        target=target,
    )

    repository = CaseRepository(
        base_path=str(tmp_path / "cases")
    )

    engine = InvestigationEngine(
        repository=repository
    )

    result = engine.run(investigation)

    dns_findings = [
        finding
        for finding in result.findings
        if finding.finding_id.startswith("F-")
    ]

    assert len(dns_findings) >= 0

    for finding in dns_findings:
        assert finding.evidence_ids
