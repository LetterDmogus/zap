import typer
import json
import os
from pathlib import Path
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Manage your To-Do list.")
console = Console()

# Simpan di Home folder agar tidak bermasalah dengan permissions pipx
TODO_FILE = Path.home() / ".zap_todo.json"

def load_todos():
    if TODO_FILE.exists():
        with open(TODO_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=4)

@app.command("add")
def add(task: str):
    """Add a new task."""
    todos = load_todos()
    todos.append({"task": task, "done": False})
    save_todos(todos)
    console.print(f"[green]✔ Task added:[/green] {task}")

@app.command("list")
def list_todos():
    """List all tasks."""
    todos = load_todos()
    if not todos:
        console.print("[yellow]Your To-Do list is empty.[/yellow]")
        return
        
    table = Table(title="⚡ Zap To-Do List", show_header=True, header_style="bold cyan")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Task")
    table.add_column("Status", justify="center")
    
    for i, todo in enumerate(todos, 1):
        status = "[green]✔[/green]" if todo["done"] else "[red]✘[/red]"
        table.add_row(str(i), todo["task"], status)
        
    console.print(table)

@app.command("done")
def done(id: int):
    """Mark a task as done by ID."""
    todos = load_todos()
    if 0 < id <= len(todos):
        todos[id-1]["done"] = True
        save_todos(todos)
        console.print(f"[green]✔ Task {id} marked as done![/green]")
    else:
        console.print(f"[red]Error: Invalid ID {id}[/red]")

@app.command("clear")
def clear():
    """Clear all completed tasks."""
    todos = load_todos()
    todos = [t for t in todos if not t["done"]]
    save_todos(todos)
    console.print("[green]Cleared all finished tasks.[/green]")

if __name__ == "__main__":
    app()
