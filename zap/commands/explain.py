import typer
import os
from rich.console import Console
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Explain code or errors.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    path: str = typer.Argument(..., help="Path to the file or a string to explain"),
):
    """Explain the logic of a file or a snippet of code."""
    content = ""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = path

    prompt = f"Explain the logic and purpose of the following code or error in a concise and clear way for a developer:\n\n{content}"
    
    client = GroqClient()
    with console.status("[bold magenta]Zap is explaining...[/bold magenta]"):
        explanation = client.ask(prompt)
    
    console.print("\n[bold magenta]Explanation:[/bold magenta]")
    console.print(Markdown(explanation))
