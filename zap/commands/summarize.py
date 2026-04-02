import typer
import os
import requests
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Summarize files, text, or URLs.")
console = Console()

def fetch_url_content(url: str):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        # Simple text extraction for now
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        return soup.get_text()
    except Exception as e:
        return f"Error fetching URL: {str(e)}"

@app.callback(invoke_without_command=True)
def main(
    path: str = typer.Argument(..., help="Path to the file, a string, or a URL to summarize"),
    max_words: int = typer.Option(100, "--words", "-w", help="Target summary length in words"),
    bullet: bool = typer.Option(False, "--bullet", "-b", help="Summarize in bullet points"),
    prose: bool = typer.Option(False, "--prose", "-p", help="Summarize in a standard paragraph"),
):
    """Summarize the content of a file, text, or a URL."""
    content = ""
    if path.startswith(("http://", "https://")):
        with console.status(f"[bold yellow]Fetching URL content: {path}...[/bold yellow]"):
            content = fetch_url_content(path)
    elif os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = path

    format_instr = ""
    if bullet:
        format_instr = " Use bullet points."
    elif prose:
        format_instr = " Use a standard paragraph format."

    prompt = f"Summarize the following text in about {max_words} words.{format_instr} Focus on key points and takeaways:\n\n{content}"
    
    client = GroqClient()
    console.print("\n[bold yellow]Zap is summarizing...[/bold yellow]")
    
    full_summary = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in client.stream_ask(prompt):
            full_summary += chunk
            live.update(Markdown(full_summary))
