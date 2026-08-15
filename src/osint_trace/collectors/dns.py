from dns import resolver

from osint_trace.core.confidence import Confidence
from osint_trace.core.evidence import Evidence


class DNSCollector:
    """Collect public DNS records for a domain."""

    RECORD_TYPES = ("A", "AAAA", "MX", "NS", "TXT")

    def __init__(self, nameservers: list[str] | None = None):
        self.resolver = resolver.Resolver()

        if nameservers:
            self.resolver.nameservers = nameservers

    def collect(
        self,
        domain: str,
        evidence_prefix: str = "EV-DNS",
    ) -> list[Evidence]:
        evidence: list[Evidence] = []
        counter = 1

        for record_type in self.RECORD_TYPES:
            try:
                answers = self.resolver.resolve(domain, record_type)

                for answer in answers:
                    value = self._normalize_answer(
                        record_type,
                        answer,
                    )

                    item = Evidence(
                        evidence_id=f"{evidence_prefix}-{counter:04d}",
                        evidence_type=f"DNS_{record_type}",
                        source="DNS",
                        value=value,
                        confidence=Confidence.HIGH,
                    )

                    item.seal()
                    evidence.append(item)

                    counter += 1

            except (
                resolver.NoAnswer,
                resolver.NXDOMAIN,
                resolver.NoNameservers,
                resolver.Timeout,
            ):
                continue

        return evidence

    @staticmethod
    def _normalize_answer(record_type: str, answer) -> str:
        if record_type == "MX":
            return f"{answer.preference} {answer.exchange}"

        if record_type == "TXT":
            return " ".join(
                part.decode("utf-8", errors="replace")
                for part in answer.strings
            )

        return str(answer)
