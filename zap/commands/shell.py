import typer
import sys
import os
import subprocess
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Translate natural language to shell commands.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    query: str = typer.Argument(..., help="What you want to do in the shell"),
    run: bool = typer.Option(False, "--run", "-r", help="Run the command directly after confirmation"),
    explain: bool = typer.Option(False, "--explain", "-e", help="Explain the command"),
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
        command = client.ask(prompt).strip()
    
    console.print(f"\n[bold cyan]Command:[/bold cyan]")
    console.print(f"[bold green]{command}[/bold green]")

    if explain:
        console.print("\n[bold magenta]Explanation:[/bold magenta]")
        full_explanation = ""
        with Live(Markdown(""), refresh_per_second=10) as live:
            explain_prompt = f"Explain this shell command in detail: {command}"
            for chunk in client.stream_ask(explain_prompt):
                full_explanation += chunk
                live.update(Markdown(full_explanation))

    if run:
        confirm = typer.confirm("\nDo you want to run this command?")
        if confirm:
            try:
                subprocess.run(command, shell=True, check=True)
            except subprocess.CalledProcessError as e:
                console.print(f"[red]Error executing command: {e}[/red]")
    else:
        console.print("\n[dim]Run this command with caution. Use -r to execute directly.[/dim]")
