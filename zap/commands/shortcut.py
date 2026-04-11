import typer
import json
import os
import subprocess
from pathlib import Path
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Manage and execute command shortcuts for your workflow.")
console = Console()

SHORTCUTS_FILE = Path.home() / ".zap_shortcuts.json"

def load_shortcuts():
    if not SHORTCUTS_FILE.exists():
        return {}
    with open(SHORTCUTS_FILE, "r") as f:
        return json.load(f)

def save_shortcuts(shortcuts):
    with open(SHORTCUTS_FILE, "w") as f:
        json.dump(shortcuts, f, indent=4)

@app.command(name="add")
def add(
    name: str = typer.Argument(..., help="Short name for the shortcut"),
    command: str = typer.Argument(..., help="The full command to execute"),
):
    """Add a new command shortcut."""
    shortcuts = load_shortcuts()
    new_id = str(len(shortcuts) + 1)
    
    # Ensure ID is unique if items were deleted
    while new_id in shortcuts:
        new_id = str(int(new_id) + 1)

    shortcuts[new_id] = {"name": name, "command": command}
    save_shortcuts(shortcuts)
    console.print(f"[bold green]Shortcut added![/bold green] ID: [bold]{new_id}[/bold], Name: {name}")

@app.command(name="list")
def list_shortcuts():
    """List all saved shortcuts."""
    shortcuts = load_shortcuts()
    if not shortcuts:
        console.print("[yellow]No shortcuts found. Add one with 'zap shortcut add'.[/yellow]")
        return

    table = Table(title="⚡ Zap Shortcuts", show_header=True, header_style="bold cyan")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Name", style="magenta")
    table.add_column("Command", style="green")

    for sc_id, data in shortcuts.items():
        table.add_row(sc_id, data["name"], data["command"])

    console.print(table)

@app.command(name="edit")
def edit(
    sc_id: str = typer.Argument(..., help="The ID of the shortcut to edit"),
):
    """Edit an existing shortcut."""
    shortcuts = load_shortcuts()
    if sc_id not in shortcuts:
        console.print(f"[red]Shortcut with ID {sc_id} not found.[/red]")
        return

    current = shortcuts[sc_id]
    console.print(f"Editing Shortcut [bold]{sc_id}[/bold] ({current['name']})")
    
    new_name = typer.prompt("New name", default=current["name"])
    new_command = typer.prompt("New command", default=current["command"])

    shortcuts[sc_id] = {"name": new_name, "command": new_command}
    save_shortcuts(shortcuts)
    console.print("[bold green]Shortcut updated successfully![/bold green]")

@app.command(name="exe")
def execute(
    sc_id: str = typer.Argument(..., help="The ID of the shortcut to execute"),
):
    """Execute a shortcut command."""
    shortcuts = load_shortcuts()
    if sc_id not in shortcuts:
        console.print(f"[red]Shortcut with ID {sc_id} not found.[/red]")
        return

    sc = shortcuts[sc_id]
    console.print(f"[bold cyan]Executing '{sc['name']}':[/bold cyan] [green]{sc['command']}[/green]\n")
    
    try:
        # Menjalankan perintah di shell asli
        subprocess.run(sc["command"], shell=True, check=True)
    except subprocess.CalledProcessError as e:
        console.print(f"\n[red]Error during execution: {e}[/red]")
    except KeyboardInterrupt:
        console.print("\n[yellow]Execution stopped by user.[/yellow]")

@app.command(name="rm")
def remove(
    sc_id: str = typer.Argument(..., help="The ID of the shortcut to remove"),
):
    """Remove a shortcut."""
    shortcuts = load_shortcuts()
    if sc_id not in shortcuts:
        console.print(f"[red]Shortcut with ID {sc_id} not found.[/red]")
        return

    name = shortcuts[sc_id]["name"]
    confirm = typer.confirm(f"Are you sure you want to delete shortcut '{name}'?")
    if confirm:
        del shortcuts[sc_id]
        save_shortcuts(shortcuts)
        console.print(f"[bold yellow]Shortcut '{name}' removed.[/bold yellow]")

if __name__ == "__main__":
    app()
