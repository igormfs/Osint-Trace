import dns.resolver

from osint_trace.collectors.dns import DNSCollector


class FakeAnswer:
    def __str__(self):
        return "93.184.216.34"


class FakeResolver:
    def resolve(self, domain, record_type):
        if record_type == "A":
            return [FakeAnswer()]

        raise dns.resolver.NoAnswer()


def test_dns_collector_collects_a_record():
    collector = DNSCollector()
    collector.resolver = FakeResolver()

    evidence = collector.collect("example.com")

    assert len(evidence) == 1

    item = evidence[0]

    assert item.evidence_id == "EV-DNS-0001"
    assert item.evidence_type == "DNS_A"
    assert item.source == "DNS"
    assert item.value == "93.184.216.34"
    assert item.sha256 is not None
