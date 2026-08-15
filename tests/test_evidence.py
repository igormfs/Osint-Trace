from osint_trace.core.evidence import Evidence


def test_evidence_can_be_sealed():
    evidence = Evidence(
        evidence_id="EV-0001",
        evidence_type="DNS_A",
        source="DNS",
        value="104.20.23.154",
    )

    assert evidence.sha256 is None

    evidence.seal()

    assert evidence.sha256 is not None
    assert len(evidence.sha256) == 64


def test_evidence_integrity_is_valid():
    evidence = Evidence(
        evidence_id="EV-0001",
        evidence_type="DNS_A",
        source="DNS",
        value="104.20.23.154",
    )

    evidence.seal()

    assert evidence.verify_integrity() is True


def test_evidence_integrity_detects_modification():
    evidence = Evidence(
        evidence_id="EV-0001",
        evidence_type="DNS_A",
        source="DNS",
        value="104.20.23.154",
    )

    evidence.seal()

    evidence.value = "8.8.8.8"

    assert evidence.verify_integrity() is False
