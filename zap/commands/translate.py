import typer
from rich.console import Console
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Translate text.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    text: str = typer.Argument(..., help="Text to translate"),
    to_lang: str = typer.Option("id", "--to", "-t", help="Target language code (e.g. en, id, ja)"),
):
    """Translate text to a target language."""
    prompt = f"Translate the following text into the language with code '{to_lang}'. Provide ONLY the translated text without extra explanation:\n\n{text}"
    
    client = GroqClient()
    with console.status(f"[bold blue]Zap is translating to {to_lang}...[/bold blue]"):
        translation = client.ask(prompt)
    
    console.print(f"\n[bold blue]Translation ({to_lang}):[/bold blue]")
    console.print(Markdown(translation))
