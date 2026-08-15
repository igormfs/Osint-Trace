from datetime import datetime
from pathlib import Path


def generate_case_id(base_path: str = "cases") -> str:
    """Generate a unique case ID based on existing cases."""

    year = datetime.now().year
    cases_path = Path(base_path)

    cases_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    prefix = f"CASE-{year}-"

    existing_numbers = []

    for path in cases_path.iterdir():
        if not path.is_dir():
            continue

        if not path.name.startswith(prefix):
            continue

        try:
            number = int(
                path.name.removeprefix(prefix)
            )
        except ValueError:
            continue

        existing_numbers.append(number)

    next_number = (
        max(existing_numbers, default=0) + 1
    )

    return f"{prefix}{next_number:04d}"
