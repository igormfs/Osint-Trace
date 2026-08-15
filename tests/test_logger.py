from pathlib import Path

from osint_trace.core.logger import InvestigationLogger


def test_logger_writes_info_event(
    tmp_path: Path,
):
    log_path = tmp_path / "investigation.log"

    logger = InvestigationLogger(log_path)

    logger.info("Investigation started")

    content = log_path.read_text(
        encoding="utf-8"
    )

    assert "INFO" in content
    assert "Investigation started" in content


def test_logger_writes_warning_event(
    tmp_path: Path,
):
    log_path = tmp_path / "investigation.log"

    logger = InvestigationLogger(log_path)

    logger.warning("Evidence warning")

    content = log_path.read_text(
        encoding="utf-8"
    )

    assert "WARN" in content
    assert "Evidence warning" in content


def test_logger_writes_error_event(
    tmp_path: Path,
):
    log_path = tmp_path / "investigation.log"

    logger = InvestigationLogger(log_path)

    logger.error("Collector failed")

    content = log_path.read_text(
        encoding="utf-8"
    )

    assert "ERROR" in content
    assert "Collector failed" in content


def test_logger_appends_events(
    tmp_path: Path,
):
    log_path = tmp_path / "investigation.log"

    logger = InvestigationLogger(log_path)

    logger.info("Investigation started")
    logger.info("Investigation completed")

    lines = log_path.read_text(
        encoding="utf-8"
    ).splitlines()

    assert len(lines) == 2
    assert "Investigation started" in lines[0]
    assert "Investigation completed" in lines[1]
