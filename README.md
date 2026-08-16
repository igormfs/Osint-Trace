``` ## Evidence Integrity

Collected evidence receives a SHA-256 hash.

The hash can later be used to verify whether the stored evidence has been modified.

Example:

text
EV-DNS-0001    ✓ INTACT
EV-DNS-0002    ✓ INTACT
EV-DNS-0003    ✓ INTACT

## DNS Analysis
Collected DNS evidence can be analyzed to generate findings associated with the corresponding evidence.

## Investigation Logging
Each investigation produces an investigation.log containing events such as:
Investigation started
Target identified
Collector started
Evidence collected
Analyzer started
Finding generated
Investigation closed
Investigation completed

## Markdown Reports
Completed investigations can be exported as Markdown reports.
Example:
PYTHONPATH=src python -m osint_trace.cli report CASE-2026-0001
This generates:
cases/CASE-2026-0001/report.md

## CLI
Show Available Commands
PYTHONPATH=src python -m osint_trace.cli --help
Show the Project Version
PYTHONPATH=src python -m osint_trace.cli version

Start an Investigation
For a domain:
PYTHONPATH=src python -m osint_trace.cli investigate target domain example.com
List Cases
PYTHONPATH=src python -m osint_trace.cli case list
Show a Case
PYTHONPATH=src python -m osint_trace.cli case show CASE-2026-0001
List Evidence
PYTHONPATH=src python -m osint_trace.cli evidence list CASE-2026-0001
Verify Evidence Integrity
PYTHONPATH=src python -m osint_trace.cli evidence verify CASE-2026-0001
Generate a Report
PYTHONPATH=src python -m osint_trace.cli report CASE-2026-0001

## Project Structure
OSINT-Trace/
├── src/
│   └── osint_trace/
│       ├── analyzers/
│       ├── collectors/
│       ├── core/
│       ├── reporting/
│       └── cli.py
│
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
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

## Installation

Clone the Repository
git clone <REPOSITORY_URL>
cd OSINT-Trace

Create a Virtual Environment
python -m venv .venv

Activate it on Fish
source .venv/bin/activate.fish

Activate it on Bash or Zsh
source .venv/bin/activate

## Install Dependencies
pip install -r requirements.txt

## Running Tests
Run the complete test suite:
PYTHONPATH=src pytest

The test suite covers:
- Investigation cases
- Case identifiers
- DNS collection
- DNS analysis
- Investigation engine
- Evidence models
- Investigation logging
- Repository persistence
- Report generation

## Investigation Workflow
The current architecture follows this general workflow:
Target
  ↓
Investigation
  ↓
Collector
  ↓
Evidence
  ↓
Analyzer
  ↓
Findings
  ↓
Persistence
  ↓
Integrity Verification
  ↓
Report

## Design Principles

## Reproducibility
Investigations should produce structured data that can be reviewed later.

## Traceability
Evidence should remain associated with its source and the findings derived from it.

## Integrity
Evidence is hashed using SHA-256 so its stored value can be verified later.

## Separation of Concerns
Collection, analysis, persistence and reporting are implemented as separate components.

## Testability
Core functionality is covered by automated tests.

## Development Status
OSINT-Trace is currently under active development.
The current implementation focuses on the foundational investigation pipeline and DNS-based collection.
Future development may expand the framework with additional collectors, analyzers, target types and reporting capabilities.

## Legal and Ethical Use
OSINT-Trace is intended for legitimate security research, authorized investigations, defensive security work and educational purposes.
Only investigate systems, domains, accounts or other targets that you are authorized to investigate.
The authors are not responsible for misuse of the software.

License
This project is distributed under the license included in the LICENSE file.
