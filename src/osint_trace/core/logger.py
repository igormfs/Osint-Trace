from datetime import datetime, timezone
from pathlib import Path


class InvestigationLogger:
    """Write structured investigation events to a log file."""

    def __init__(self, log_path: str | Path):
        self.log_path = Path(log_path)

    def _write(
        self,
        level: str,
        message: str,
    ) -> None:
        self.log_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now(
            timezone.utc
        ).isoformat()

        line = (
            f"{timestamp} "
            f"{level.upper():<5} "
            f"{message}\n"
        )

        with self.log_path.open(
            "a",
            encoding="utf-8",
        ) as file:
            file.write(line)

    def info(self, message: str) -> None:
        """Write an informational event."""

        self._write(
            "INFO",
            message,
        )

    def warning(self, message: str) -> None:
        """Write a warning event."""

        self._write(
            "WARN",
            message,
        )

    def error(self, message: str) -> None:
        """Write an error event."""

        self._write(
            "ERROR",
            message,
        )
