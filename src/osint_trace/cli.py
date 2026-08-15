import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from osint_trace.core.case import Investigation
from osint_trace.core.case_id import generate_case_id
from osint_trace.core.engine import InvestigationEngine
from osint_trace.core.logger import InvestigationLogger
from osint_trace.core.models import Target, TargetType
from osint_trace.core.repository import CaseRepository
from osint_trace.reporting import InvestigationReport


app = typer.Typer(
    name="osint-trace",
    help="Open-source intelligence investigation framework.",
)

console = Console()

investigate_app = typer.Typer(
    help="Start and manage OSINT investigations.",
)

case_app = typer.Typer(
    help="Manage investigation cases.",
)

evidence_app = typer.Typer(
    help="Inspect collected evidence.",
)

app.add_typer(
    investigate_app,
    name="investigate",
)

app.add_typer(
    case_app,
    name="case",
)

app.add_typer(
    evidence_app,
    name="evidence",
)


@app.command()
def version():
    """Show the OSINT-Trace version."""

    console.print(
        "[bold]OSINT-Trace[/bold] v0.1.0"
    )


@app.command()
def report(
    case_id: str = typer.Argument(
        ...,
        help="Case ID.",
    ),
):
    """Generate a Markdown investigation report."""

    repository = CaseRepository()

    try:
        report_generator = InvestigationReport(
            case_id,
            repository=repository,
        )

        report_path = (
            repository.base_path
            / case_id
            / "report.md"
        )

        report_generator.save(
            report_path
        )

    except FileNotFoundError as error:
        console.print(
            f"[red]{error}[/red]"
        )
        raise typer.Exit(code=1)

    console.print(
        Panel(
            f"[bold]Case:[/bold] {case_id}\n"
            f"[bold]Report:[/bold] "
            f"{report_path}\n"
            f"[bold]Format:[/bold] Markdown",
            title="OSINT-Trace Report",
        )
    )

    console.print(
        "[green]Report generated successfully.[/green]"
    )


@investigate_app.command("target")
def investigate_target(
    target_type: str = typer.Argument(
        ...,
        help="Target type: domain, ip, email or username.",
    ),
    target: str = typer.Argument(
        ...,
        help="Target value.",
    ),
):
    """Start an investigation against a target."""

    try:
        parsed_type = TargetType(target_type)
    except ValueError:
        console.print(
            f"[red]Invalid target type:[/red] {target_type}"
        )
        raise typer.Exit(code=1)

    case_id = generate_case_id()

    target_model = Target(
        type=parsed_type,
        value=target,
    )

    investigation = Investigation(
        case_id=case_id,
        target=target_model,
    )

    repository = CaseRepository()

    case_path = (
        repository.base_path / case_id
    )

    case_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    logger = InvestigationLogger(
        case_path / "investigation.log"
    )

    logger.info(
        "Investigation started"
    )

    logger.info(
        f"Target: {target}"
    )

    logger.info(
        f"Target type: {target_type}"
    )

    engine = InvestigationEngine(
        repository=repository,
        logger=logger,
    )

    console.print(
        Panel(
            f"[bold]Case:[/bold] {case_id}\n"
            f"[bold]Target:[/bold] {target}\n"
            f"[bold]Type:[/bold] {target_type}\n"
            f"[bold]Status:[/bold] RUNNING",
            title="OSINT-Trace",
        )
    )

    logger.info(
        "Investigation engine started"
    )

    result = engine.run(
        investigation
    )

    console.print(
        "\n[green]Investigation completed.[/green]"
    )

    console.print(
        f"Evidence collected: "
        f"{len(result.evidence)}"
    )

    console.print(
        f"Findings generated: "
        f"{len(result.findings)}"
    )

    if result.findings:
        console.print(
            "\n[bold]Findings[/bold]"
        )

        for finding in result.findings:
            console.print(
                Panel(
                    f"[bold]Title:[/bold] "
                    f"{finding.title}\n"
                    f"[bold]Confidence:[/bold] "
                    f"{finding.confidence}\n"
                    f"[bold]Description:[/bold] "
                    f"{finding.description}\n"
                    f"[bold]Evidence:[/bold] "
                    f"{', '.join(finding.evidence_ids)}",
                    title=finding.finding_id,
                )
            )

    console.print(
        f"\nCase saved: cases/{case_id}"
    )

    console.print(
        "Investigation log: "
        f"cases/{case_id}/investigation.log"
    )

    logger.info(
        "Investigation completed"
    )


@case_app.command("list")
def list_cases():
    """List saved investigation cases."""

    repository = CaseRepository()

    cases = repository.list_cases()

    if not cases:
        console.print(
            "[yellow]No cases found.[/yellow]"
        )
        return

    table = Table(
        title="Investigation Cases"
    )

    table.add_column("Case ID")
    table.add_column("Status")
    table.add_column("Target")
    table.add_column("Type")

    for case_id in cases:
        try:
            case = repository.load_case(
                case_id
            )
        except FileNotFoundError:
            continue

        target = case["target"]

        table.add_row(
            case_id,
            case["status"],
            target["value"],
            target["type"],
        )

    console.print(table)


@case_app.command("show")
def show_case(
    case_id: str = typer.Argument(
        ...,
        help="Case ID.",
    ),
):
    """Show details of a saved case."""

    repository = CaseRepository()

    try:
        case = repository.load_case(
            case_id
        )
    except FileNotFoundError as error:
        console.print(
            f"[red]{error}[/red]"
        )
        raise typer.Exit(code=1)

    target = case["target"]

    console.print(
        Panel(
            f"[bold]Case:[/bold] "
            f"{case['case_id']}\n"
            f"[bold]Target:[/bold] "
            f"{target['value']}\n"
            f"[bold]Type:[/bold] "
            f"{target['type']}\n"
            f"[bold]Status:[/bold] "
            f"{case['status']}\n"
            f"[bold]Created:[/bold] "
            f"{case['created_at']}\n"
            f"[bold]Findings:[/bold] "
            f"{len(case.get('findings', []))}",
            title="Case Details",
        )
    )


@evidence_app.command("list")
def list_evidence(
    case_id: str = typer.Argument(
        ...,
        help="Case ID.",
    ),
):
    """List evidence belonging to a case."""

    repository = CaseRepository()

    try:
        evidence_items = (
            repository.list_evidence(
                case_id
            )
        )
    except FileNotFoundError as error:
        console.print(
            f"[red]{error}[/red]"
        )
        raise typer.Exit(code=1)

    if not evidence_items:
        console.print(
            "[yellow]No evidence found.[/yellow]"
        )
        return

    table = Table(
        title=f"Evidence — {case_id}"
    )

    table.add_column("ID")
    table.add_column("Type")
    table.add_column("Source")
    table.add_column("Value")
    table.add_column("Confidence")

    for item in evidence_items:
        table.add_row(
            item["evidence_id"],
            item["evidence_type"],
            item["source"],
            item["value"],
            item["confidence"],
        )

    console.print(table)


@evidence_app.command("verify")
def verify_evidence(
    case_id: str = typer.Argument(
        ...,
        help="Case ID.",
    ),
):
    """Verify SHA-256 integrity of case evidence."""

    repository = CaseRepository()

    try:
        results = (
            repository.verify_evidence_integrity(
                case_id
            )
        )
    except FileNotFoundError as error:
        console.print(
            f"[red]{error}[/red]"
        )
        raise typer.Exit(code=1)

    if not results:
        console.print(
            "[yellow]No evidence found.[/yellow]"
        )
        return

    table = Table(
        title=f"Evidence Integrity — {case_id}"
    )

    table.add_column("Evidence ID")
    table.add_column("Status")

    for result in results:
        status = result["status"]

        if status == "INTACT":
            display_status = (
                "[green]✓ INTACT[/green]"
            )
        elif status == "MODIFIED":
            display_status = (
                "[red]⚠ MODIFIED[/red]"
            )
        else:
            display_status = (
                "[yellow]? NO HASH[/yellow]"
            )

        table.add_row(
            result["evidence_id"],
            display_status,
        )

    console.print(table)


if __name__ == "__main__":
    app()
