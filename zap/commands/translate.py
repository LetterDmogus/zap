import typer
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Translate text.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    text: str = typer.Argument(..., help="Text to translate"),
    to_lang: str = typer.Option("id", "--to", "-t", help="Target language code (e.g. en, id, ja)"),
    formal: bool = typer.Option(False, "--formal", "-f", help="Use formal tone"),
    slang: bool = typer.Option(False, "--slang", "-s", help="Use slang/casual tone"),
):
    """Translate text to a target language with optional context."""
    tone = ""
    if formal:
        tone = " using a formal and professional tone."
    elif slang:
        tone = " using a very casual, slang, or street-style tone."

    prompt = f"Translate the following text into the language with code '{to_lang}'.{tone} Provide ONLY the translated text without extra explanation:\n\n{text}"
    
    client = GroqClient()
    console.print(f"\n[bold blue]Zap is translating to {to_lang}...[/bold blue]")
    
    full_translation = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in client.stream_ask(prompt):
            full_translation += chunk
            live.update(Markdown(full_translation))
