import typer
import sys
from rich.console import Console
from zap.api import GroqClient

app = typer.Typer(help="Translate natural language to shell commands.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    query: str = typer.Argument(..., help="What you want to do in the shell"),
):
    """Translate natural language into a bash/zsh command."""
    prompt = (
        "Translate the following natural language request into a single, functional "
        "shell command for Bash or Zsh. Provide ONLY the command itself without "
        "any extra explanation or text:\n\n"
        f"{query}"
    )
    
    client = GroqClient()
    with console.status("[bold cyan]Zap is figuring out the command...[/bold cyan]"):
        command = client.ask(prompt)
    
    console.print(f"\n[bold cyan]Command:[/bold cyan]")
    console.print(f"[bold green]{command.strip()}[/bold green]")
    console.print("\n[dim]Run this command with caution.[/dim]")
