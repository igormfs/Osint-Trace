from osint_trace.core.evidence import Evidence
from osint_trace.core.models import Finding


class DNSAnalyzer:
    """Analyze DNS evidence and generate findings."""

    def analyze(
        self,
        evidence: list[Evidence],
    ) -> list[Finding]:

        findings = []

        for item in evidence:
            if item.evidence_type == "DNS_A":
                findings.append(
                    Finding(
                        finding_id=f"F-{len(findings) + 1:04d}",
                        title="IPv4 associado ao domínio identificado",
                        description=(
                            f"O domínio possui o endereço IPv4 "
                            f"{item.value} associado através "
                            f"de um registro DNS A."
                        ),
                        confidence="HIGH",
                        evidence_ids=[
                            item.evidence_id
                        ],
                    )
                )

        return findings
