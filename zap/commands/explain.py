import typer
import os
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Explain code, errors, or refactor.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    path: str = typer.Argument(..., help="Path to the file or a string to explain"),
    refactor: bool = typer.Option(False, "--refactor", "-r", help="Suggest refactored version of the code"),
):
    """Explain the logic of a file or a snippet of code, with optional refactor."""
    content = ""
    is_file = False
    if os.path.exists(path):
        is_file = True
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = path

    mode = "explain"
    if refactor:
        mode = "refactor"
        prompt = f"Refactor the following code for better performance, readability, and modern standards. Provide the refactored code and explain the changes:\n\n{content}"
    else:
        prompt = f"Explain the logic and purpose of the following code or error. If it is an error, provide a clear explanation and a fix suggestion:\n\n{content}"
    
    client = GroqClient()
    console.print(f"\n[bold magenta]Zap is {mode}ing...[/bold magenta]")
    
    full_response = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in client.stream_ask(prompt):
            full_response += chunk
            live.update(Markdown(full_response))
