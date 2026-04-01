import typer
import os
from rich.console import Console
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Summarize files or text.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    path: str = typer.Argument(..., help="Path to the file or a string to summarize"),
    max_words: int = typer.Option(100, "--words", "-w", help="Target summary length in words"),
):
    """Summarize the content of a file or a provided text."""
    content = ""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = path

    prompt = f"Summarize the following text in about {max_words} words. Focus on key points and takeaways:\n\n{content}"
    
    client = GroqClient()
    with console.status("[bold yellow]Zap is summarizing...[/bold yellow]"):
        summary = client.ask(prompt)
    
    console.print("\n[bold yellow]Summary:[/bold yellow]")
    console.print(Markdown(summary))
