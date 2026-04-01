import typer
import os
from pathlib import Path
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Manage Zap configuration.")
console = Console()

DOTENV_PATH = Path(__file__).parent.parent / ".env"

MODELS = {
    "1": "llama-3.3-70b-versatile",
    "2": "openai/gpt-oss-120b",
    "3": "qwen/qwen3-32b",
    "4": "groq/compound-mini"
}

@app.command("set-key")
def set_key(key: str):
    """Set the Groq API Key."""
    _update_env("GROQ_API_KEY", key)
    console.print(f"[bold green]Success![/bold green] API Key has been saved.")

@app.command("set-model")
def set_model(choice: str):
    """Set the default model for Zap (1-4)."""
    model_id = MODELS.get(choice)
    if not model_id:
        console.print(f"[red]Error: Invalid choice '{choice}'. Please select 1-4.[/red]")
        return
        
    _update_env("DEFAULT_MODEL", model_id)
    console.print(f"[bold green]Success![/bold green] Default model is now set to: [cyan]{model_id}[/cyan]")

@app.command("list-models")
def list_models():
    """List available models and their IDs."""
    table = Table(title="⚡ Available Groq Models", show_header=True, header_style="bold cyan")
    table.add_column("Alias", style="dim", width=6)
    table.add_column("Model ID")
    
    for alias, mid in MODELS.items():
        table.add_row(alias, mid)
        
    console.print(table)

def _update_env(key: str, value: str):
    """Helper to update keys in .env file."""
    lines = []
    if DOTENV_PATH.exists():
        with open(DOTENV_PATH, "r") as f:
            lines = f.readlines()
            
    updated = False
    new_lines = []
    for line in lines:
        if line.startswith(f"{key}="):
            new_lines.append(f"{key}={value}\n")
            updated = True
        else:
            new_lines.append(line)
            
    if not updated:
        new_lines.append(f"{key}={value}\n")
        
    with open(DOTENV_PATH, "w") as f:
        f.writelines(new_lines)
