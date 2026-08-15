from osint_trace.analyzers.dns import DNSAnalyzer
from osint_trace.collectors.dns import DNSCollector
from osint_trace.core.case import Investigation
from osint_trace.core.logger import InvestigationLogger
from osint_trace.core.models import TargetType
from osint_trace.core.repository import CaseRepository


class InvestigationEngine:
    """Coordinate collectors, analyzers and persistence."""

    def __init__(
        self,
        repository: CaseRepository | None = None,
        logger: InvestigationLogger | None = None,
    ):
        self.repository = repository or CaseRepository()
        self.logger = logger

    def run(
        self,
        investigation: Investigation,
    ) -> Investigation:
        target = investigation.target

        if target.type == TargetType.DOMAIN:
            collector = DNSCollector()

            if self.logger:
                self.logger.info(
                    "Collector started: DNS"
                )

            evidence = collector.collect(
                target.value
            )

            for item in evidence:
                if self.logger:
                    self.logger.info(
                        f"Evidence collected: "
                        f"{item.evidence_id}"
                    )

            investigation.add_evidence_batch(
                evidence
            )

            if self.logger:
                self.logger.info(
                    "Collector completed: DNS"
                )

            analyzer = DNSAnalyzer()

            if self.logger:
                self.logger.info(
                    "Analyzer started: DNS"
                )

            findings = analyzer.analyze(
                evidence
            )

            for finding in findings:
                investigation.add_finding(
                    finding
                )

                if self.logger:
                    self.logger.info(
                        f"Finding generated: "
                        f"{finding.finding_id}"
                    )

            if self.logger:
                self.logger.info(
                    "Analyzer completed: DNS"
                )

        investigation.close()

        if self.logger:
            self.logger.info(
                "Investigation closed"
            )

        self.repository.save(
            investigation
        )

        if self.logger:
            self.logger.info(
                "Investigation data persisted"
            )

        return investigation
