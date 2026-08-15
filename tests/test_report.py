from osint_trace.core.case import Investigation
from osint_trace.core.models import Target, TargetType
from osint_trace.core.repository import CaseRepository
from osint_trace.reporting import InvestigationReport


def create_investigation():
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    return Investigation(
        case_id="CASE-REPORT-0001",
        target=target,
    )


def test_report_contains_case_information(
    tmp_path,
):
    repository = CaseRepository(
        base_path=str(tmp_path)
    )

    investigation = create_investigation()

    repository.save(
        investigation
    )

    report = InvestigationReport(
        investigation.case_id,
        repository=repository,
    )

    content = report.render()

    assert (
        "# OSINT-Trace Investigation Report"
        in content
    )

    assert "## Case" in content

    assert (
        investigation.case_id
        in content
    )

    assert (
        investigation.target.value
        in content
    )


def test_report_contains_evidence(
    tmp_path,
):
    repository = CaseRepository(
        base_path=str(tmp_path)
    )

    investigation = create_investigation()

    repository.save(
        investigation
    )

    report = InvestigationReport(
        investigation.case_id,
        repository=repository,
    )

    content = report.render()

    assert "## Evidence" in content
