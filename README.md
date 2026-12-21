<div align="center">

# `OSINT-Trace`

**Open-source intelligence investigation framework focused on structured evidence collection, SHA-256 integrity verification, DNS analysis, and reproducible Markdown reporting.**

[![Python](https://img.shields.io/badge/Python-3.11+-141418?style=for-the-badge&logo=python&logoColor=white)](requirements.txt)
[![Typer CLI](https://img.shields.io/badge/CLI-Typer_%2B_Rich-141418?style=for-the-badge&logo=gnubash&logoColor=white)](src/osint_trace/cli.py)
[![Pydantic](https://img.shields.io/badge/Models-Pydantic-141418?style=for-the-badge&logo=pydantic&logoColor=white)](src/osint_trace/core/models.py)
[![Integrity](https://img.shields.io/badge/Integrity-SHA--256-141418?style=for-the-badge&logo=shieldsdotio&logoColor=white)](src/osint_trace/core/evidence.py)
[![Author](https://img.shields.io/badge/Author-@slicesec-0b0b0e?style=for-the-badge)](https://slicesec.me/#osint)

</div>

---

## Core Capabilities

| Pillar | Implementation |
| :--- | :--- |
| **Evidence Integrity** | Every collected artifact receives a deterministic **SHA-256** hash to detect tampering (`✓ INTACT`). |
| **DNS Collection & Analysis** | Structured DNS collection and automated finding generation linked directly to source evidence. |
| **Investigation Audit Log** | Timestamped `investigation.log` tracking lifecycle events from target identification to case completion. |
| **Markdown Reporting** | Generates structured case reports under `cases/<CASE-ID>/report.md`. |
| **Modular Architecture** | Clear separation between `collectors/`, `analyzers/`, `core/`, `exporters/`, and `reporting/`. |

---

## Investigation Workflow

```text
Target ─▶ Investigation ─▶ Collector ─▶ Evidence (SHA-256) ─▶ Analyzer ─▶ Findings ─▶ Persistence ─▶ Integrity Check ─▶ Markdown Report
```

### Example Integrity Verification

```text
EV-DNS-0001    ✓ INTACT
EV-DNS-0002    ✓ INTACT
EV-DNS-0003    ✓ INTACT
```

### Example Audit Log Events

```text
Investigation started
Target identified
Collector started
Evidence collected
Analyzer started
Finding generated
Investigation closed
Investigation completed
```

---

## CLI Usage

```bash
# Show available commands & version
PYTHONPATH=src python -m osint_trace.cli --help
PYTHONPATH=src python -m osint_trace.cli version

# Start a domain investigation
PYTHONPATH=src python -m osint_trace.cli investigate target domain example.com

# Manage cases & inspect evidence
PYTHONPATH=src python -m osint_trace.cli case list
PYTHONPATH=src python -m osint_trace.cli case show CASE-2026-0001
PYTHONPATH=src python -m osint_trace.cli evidence list CASE-2026-0001
PYTHONPATH=src python -m osint_trace.cli evidence verify CASE-2026-0001

# Generate Markdown report -> cases/CASE-2026-0001/report.md
PYTHONPATH=src python -m osint_trace.cli report CASE-2026-0001
```

---

## Installation & Tests

```bash
# 1. Clone repository
git clone https://github.com/igormfs/Osint-Trace.git
cd Osint-Trace

# 2. Create & activate virtual environment
python -m venv .venv
source .venv/bin/activate        # Bash / Zsh
# source .venv/bin/activate.fish # Fish
# .\.venv\Scripts\Activate.ps1   # Windows PowerShell

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run full test suite
PYTHONPATH=src pytest
```

<details>
<summary><strong>Project Structure & Test Coverage (10 test modules)</strong></summary>

```text
Osint-Trace/
├── src/
│   └── osint_trace/
│       ├── analyzers/
│       │   └── dns.py
│       ├── collectors/
│       │   └── dns.py
│       ├── core/
│       │   ├── case.py
│       │   ├── case_id.py
│       │   ├── confidence.py
│       │   ├── engine.py
│       │   ├── evidence.py
│       │   ├── logger.py
│       │   ├── models.py
│       │   └── repository.py
│       ├── exporters/
│       ├── reporting/
│       │   └── report.py
│       └── cli.py
├── tests/
│   ├── test_case.py
│   ├── test_case_id.py
│   ├── test_dns.py
│   ├── test_dns_analyzer.py
│   ├── test_engine.py
│   ├── test_evidence.py
│   ├── test_logger.py
│   ├── test_models.py
│   ├── test_report.py
│   └── test_repository.py
├── LICENSE
├── README.md
└── requirements.txt
```

</details>

---

## Design Principles

- **Reproducibility:** Investigations produce structured data that can be reviewed and audited later.
- **Traceability:** Every finding remains linked to its source collector and evidence ID.
- **Integrity:** Stored evidence is hashed with **SHA-256** for independent verification.
- **Separation of Concerns:** Collection, analysis, persistence, and reporting are isolated layers.
- **Testability:** Core models, engine, logging, persistence, and reporting are covered by automated `pytest` tests.

## Legal & Ethical Use

> `OSINT-Trace` is intended strictly for legitimate security research, authorized investigations, defensive security work, and educational purposes. Only investigate systems, domains, or targets you are authorized to assess.

---

<div align="center">
  <sub>Licensed under the terms in <a href="LICENSE">LICENSE</a> • <a href="https://slicesec.me/#osint">slicesec.me</a></sub>
</div>
