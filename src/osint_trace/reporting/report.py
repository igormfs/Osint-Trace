from pathlib import Path

from osint_trace.core.repository import CaseRepository


class InvestigationReport:
    """Generate a human-readable investigation report."""

    def __init__(
        self,
        case_id: str,
        repository: CaseRepository | None = None,
    ):
        self.case_id = case_id
        self.repository = (
            repository or CaseRepository()
        )

    def render(self) -> str:
        case = self.repository.load_case(
            self.case_id
        )

        evidence = self.repository.list_evidence(
            self.case_id
        )

        target = case["target"]

        lines: list[str] = []

        lines.append(
            "# OSINT-Trace Investigation Report"
        )
        lines.append("")

        lines.append("## Case")
        lines.append("")

        lines.append(
            f"- Case ID: {case['case_id']}"
        )
        lines.append(
            f"- Target: {target['value']}"
        )
        lines.append(
            f"- Target type: {target['type']}"
        )
        lines.append(
            f"- Status: {case['status']}"
        )
        lines.append(
            f"- Created at: {case['created_at']}"
        )
        lines.append("")

        lines.append("## Evidence")
        lines.append("")

        if not evidence:
            lines.append(
                "No evidence was collected."
            )
            lines.append("")
        else:
            for item in evidence:
                lines.append(
                    f"### {item['evidence_id']}"
                )
                lines.append("")

                lines.append(
                    f"- Type: "
                    f"{item['evidence_type']}"
                )
                lines.append(
                    f"- Source: "
                    f"{item['source']}"
                )
                lines.append(
                    f"- Value: "
                    f"{item['value']}"
                )
                lines.append(
                    f"- Confidence: "
                    f"{item['confidence']}"
                )
                lines.append(
                    f"- SHA-256: "
                    f"{item['sha256']}"
                )
                lines.append(
                    f"- Collected at: "
                    f"{item['collected_at']}"
                )
                lines.append("")

        findings = case.get(
            "findings",
            [],
        )

        lines.append("## Findings")
        lines.append("")

        if not findings:
            lines.append(
                "No findings were generated."
            )
            lines.append("")
        else:
            for finding in findings:
                lines.append(
                    f"### {finding['finding_id']}"
                )
                lines.append("")

                lines.append(
                    f"- Title: "
                    f"{finding['title']}"
                )
                lines.append(
                    f"- Confidence: "
                    f"{finding['confidence']}"
                )
                lines.append(
                    f"- Description: "
                    f"{finding['description']}"
                )
                lines.append(
                    f"- Evidence: "
                    f"{', '.join(finding['evidence_ids'])}"
                )
                lines.append("")

        return "\n".join(lines)

    def save(self, path: Path) -> Path:
        """Save the report to disk."""

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        path.write_text(
            self.render(),
            encoding="utf-8",
        )

        return path
