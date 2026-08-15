from osint_trace.analyzers.dns import DNSAnalyzer
from osint_trace.core.evidence import Evidence


def test_dns_analyzer_creates_finding():
    evidence = Evidence(
        evidence_id="EV-DNS-0001",
        evidence_type="DNS_A",
        source="DNS",
        value="104.20.23.154",
    )

    evidence.seal()

    analyzer = DNSAnalyzer()

    findings = analyzer.analyze(
        [evidence]
    )

    assert len(findings) == 1

    finding = findings[0]

    assert finding.finding_id == "F-0001"
    assert finding.confidence == "HIGH"
    assert finding.evidence_ids == [
        "EV-DNS-0001"
    ]
