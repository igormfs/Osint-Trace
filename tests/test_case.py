from osint_trace.core.case import Investigation
from osint_trace.core.models import (
    Finding,
    Target,
    TargetType,
)


def test_investigation_can_add_finding():
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    investigation = Investigation(
        case_id="CASE-2026-0005",
        target=target,
    )

    finding = Finding(
        finding_id="F-0001",
        title="IPv4 identificado",
        description=(
            "O domínio possui um registro DNS A."
        ),
        confidence="HIGH",
        evidence_ids=["EV-DNS-0001"],
    )

    investigation.add_finding(finding)

    assert len(investigation.findings) == 1
    assert (
        investigation.findings[0].finding_id
        == "F-0001"
    )


def test_investigation_can_be_closed():
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    investigation = Investigation(
        case_id="CASE-2026-0006",
        target=target,
    )

    assert investigation.status == "OPEN"

    investigation.close()

    assert investigation.status == "COMPLETED"
