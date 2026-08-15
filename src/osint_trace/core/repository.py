import hashlib
import json
from pathlib import Path

from osint_trace.core.case import Investigation


class CaseRepository:
    """Persist and retrieve investigations on the local filesystem."""

    def __init__(self, base_path: str = "cases"):
        self.base_path = Path(base_path)

    def save(self, investigation: Investigation) -> Path:
        case_path = self.base_path / investigation.case_id
        evidence_path = case_path / "evidence"

        evidence_path.mkdir(
            parents=True,
            exist_ok=True,
        )

        case_data = investigation.model_dump(
            mode="json",
            exclude={"evidence"},
        )

        case_file = case_path / "case.json"

        case_file.write_text(
            json.dumps(
                case_data,
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        for evidence in investigation.evidence:
            evidence_file = (
                evidence_path
                / f"{evidence.evidence_id}.json"
            )

            evidence_file.write_text(
                json.dumps(
                    evidence.model_dump(
                        mode="json"
                    ),
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

        return case_path

    def list_cases(self) -> list[str]:
        """Return all saved case IDs."""

        if not self.base_path.exists():
            return []

        return sorted(
            path.name
            for path in self.base_path.iterdir()
            if path.is_dir()
            and (path / "case.json").exists()
        )

    def load_case(self, case_id: str) -> dict:
        """Load a case JSON document."""

        case_file = (
            self.base_path
            / case_id
            / "case.json"
        )

        if not case_file.exists():
            raise FileNotFoundError(
                f"Case not found: {case_id}"
            )

        return json.loads(
            case_file.read_text(
                encoding="utf-8"
            )
        )

    def list_evidence(
        self,
        case_id: str,
    ) -> list[dict]:
        """Return all evidence belonging to a case."""

        evidence_path = (
            self.base_path
            / case_id
            / "evidence"
        )

        if not evidence_path.exists():
            raise FileNotFoundError(
                f"Case not found: {case_id}"
            )

        evidence_items = []

        for evidence_file in sorted(
            evidence_path.glob("*.json")
        ):
            evidence_items.append(
                json.loads(
                    evidence_file.read_text(
                        encoding="utf-8"
                    )
                )
            )

        return evidence_items

    def verify_evidence_integrity(
        self,
        case_id: str,
    ) -> list[dict]:
        """Verify SHA-256 integrity of all case evidence."""

        evidence_items = self.list_evidence(
            case_id
        )

        results = []

        for item in evidence_items:
            stored_hash = item.get("sha256")

            if not stored_hash:
                results.append(
                    {
                        "evidence_id": item[
                            "evidence_id"
                        ],
                        "status": "NO_HASH",
                    }
                )
                continue

            current_hash = hashlib.sha256(
                item["value"].encode("utf-8")
            ).hexdigest()

            status = (
                "INTACT"
                if current_hash == stored_hash
                else "MODIFIED"
            )

            results.append(
                {
                    "evidence_id": item[
                        "evidence_id"
                    ],
                    "status": status,
                    "stored_hash": stored_hash,
                    "current_hash": current_hash,
                }
            )

        return results

    def log_path(
        self,
        case_id: str,
    ) -> Path:
        """Return the investigation log path."""

        case_path = (
            self.base_path / case_id
        )

        if not case_path.exists():
            raise FileNotFoundError(
                f"Case not found: {case_id}"
            )

        return case_path / "investigation.log"
