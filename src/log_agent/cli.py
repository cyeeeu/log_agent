from typing import List

import typer
from rich.console import Console
from rich.table import Table

from .todo import Todo, add_todo, complete_todo, list_todos, rollover_todos, today_todos


app = typer.Typer(help="Minimal todo CLI for Log Agent.")
console = Console()


def _render_todos(todos: List[Todo], empty_message: str) -> None:
    if not todos:
        console.print(empty_message, style="dim")
        return

    table = Table(show_header=True, header_style="bold")
    table.add_column("ID", justify="right")
    table.add_column("Priority")
    table.add_column("Domain")
    table.add_column("Status")
    table.add_column("Due")
    table.add_column("Title")

    for item in todos:
        status_style = "green" if item.status == "done" else "yellow"
        table.add_row(
            str(item.id),
            item.priority,
            item.domain,
            f"[{status_style}]{item.status}[/{status_style}]",
            item.due_date,
            item.title,
        )

    console.print(table)


@app.command()
def add(
    title: str = typer.Argument(..., help="Task title."),
    priority: str = typer.Option("P2", "--priority", "-p", help="Priority, for example P1."),
    domain: str = typer.Option("General", "--domain", "-d", help="Task domain."),
) -> None:
    """Add a todo due today."""
    item = add_todo(title=title, priority=priority, domain=domain)
    console.print(f"Added todo #{item.id}: {item.title}", style="green")


@app.command()
def today() -> None:
    """Show open todos due today."""
    _render_todos(today_todos(), "No open todos due today.")


@app.command()
def done(todo_id: int = typer.Argument(..., help="Todo ID.")) -> None:
    """Mark a todo as done."""
    item = complete_todo(todo_id)
    if item is None:
        console.print(f"Todo #{todo_id} not found.", style="red")
        raise typer.Exit(code=1)
    console.print(f"Done todo #{item.id}: {item.title}", style="green")


@app.command()
def rollover() -> None:
    """Move overdue open todos to today."""
    items = rollover_todos()
    _render_todos(items, "No overdue open todos to roll over.")


@app.command("list")
def list_command() -> None:
    """Show all todos."""
    _render_todos(list_todos(), "No todos yet.")


if __name__ == "__main__":
    app()
