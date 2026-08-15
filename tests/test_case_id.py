from pathlib import Path

from osint_trace.core.case_id import generate_case_id


def test_generate_first_case_id(tmp_path: Path):
    case_id = generate_case_id(
        base_path=str(tmp_path / "cases")
    )

    assert case_id == "CASE-2026-0001"


def test_generate_next_case_id(tmp_path: Path):
    cases_path = tmp_path / "cases"

    (cases_path / "CASE-2026-0001").mkdir(
        parents=True
    )

    (cases_path / "CASE-2026-0002").mkdir()

    case_id = generate_case_id(
        base_path=str(cases_path)
    )

    assert case_id == "CASE-2026-0003"
