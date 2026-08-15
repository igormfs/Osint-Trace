from osint_trace.core.models import (
    Finding,
    Target,
    TargetType,
)


def test_domain_target():
    target = Target(
        type=TargetType.DOMAIN,
        value="example.com",
    )

    assert target.type == TargetType.DOMAIN
    assert target.value == "example.com"


def test_ip_target():
    target = Target(
        type=TargetType.IP,
        value="8.8.8.8",
    )

    assert target.type == TargetType.IP
    assert target.value == "8.8.8.8"


def test_finding():
    finding = Finding(
        finding_id="F-0001",
        title="IPv4 associado ao domínio identificado",
        description=(
            "O domínio resolve para um endereço IPv4."
        ),
        confidence="HIGH",
        evidence_ids=["EV-DNS-0001"],
    )

    assert finding.finding_id == "F-0001"
    assert finding.confidence == "HIGH"
    assert finding.evidence_ids == ["EV-DNS-0001"]
