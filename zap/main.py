import typer
import os
from rich.console import Console
from rich.markdown import Markdown
from zap.api import GroqClient
from typing import Optional
from dotenv import load_dotenv

# Import commands
from zap.commands import config, summarize, translate, explain, readme, shell, dashboard, timer, todo, ip, tree, shortcut

# Load env to get defaults
load_dotenv()

app = typer.Typer(help="⚡ Zap: A CLI Utility Tool Powered by Groq API.")
console = Console()

# Add subcommands
app.add_typer(dashboard.app, name="dashboard")
app.add_typer(config.app, name="config")
app.add_typer(summarize.app, name="summarize")
app.add_typer(summarize.app, name="sm", help="Alias for summarize")
app.add_typer(translate.app, name="translate")
app.add_typer(translate.app, name="tr", help="Alias for translate")
app.add_typer(explain.app, name="explain")
app.add_typer(explain.app, name="ex", help="Alias for explain")
app.add_typer(readme.app, name="readme")
app.add_typer(shell.app, name="shell")
app.add_typer(timer.app, name="timer")
app.add_typer(todo.app, name="todo")
app.add_typer(ip.app, name="ip")
app.add_typer(tree.app, name="tree")
app.add_typer(shortcut.app, name="shortcut")
app.add_typer(shortcut.app, name="sc", help="Alias for shortcut")

# Mapping alias untuk mempermudah --model cepat
MODELS_ALIAS = {
    "1": "llama-3.3-70b-versatile",
    "2": "openai/gpt-oss-120b",
    "3": "qwen/qwen3-32b",
    "4": "groq/compound-mini"
}

from rich.live import Live

# ... (MODELS_ALIAS remains the same)

@app.command()
def ask(
    question: str = typer.Argument(..., help="Pertanyaan untuk Zap"),
    model_alias: Optional[str] = typer.Option(None, "--model", "-m", help="Pilih model sementara (1-4)"),
    nerd: bool = typer.Option(False, "--nerd", "-n", help="Mode Nerd: Jawaban detail."),
    compact: bool = typer.Option(False, "--compact", "-c", help="Mode Compact: 1 paragraf."),
    quick: bool = typer.Option(False, "--quick", "-q", help="Mode Quick: 1-2 kalimat."),
):
    """Tanya Zap menggunakan Groq AI."""

    model_id = None
    if model_alias:
        model_id = MODELS_ALIAS.get(model_alias)
        if not model_id:
            console.print(f"[red]Error: Model alias '{model_alias}' tidak ditemukan.[/red]")
            return

    if not model_id:
        model_id = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")

    # Instruksi gaya jawaban
    instruction = "Jawablah pertanyaan berikut dengan gaya asisten yang cerdas."
    if nerd:
        instruction = "Jawablah dengan sangat detail, teknis, dan mendalam namun tetap efisien."
    elif compact:
        instruction = "Jawablah secara padat dan ringkas dalam tepat SATU paragraf saja."
    elif quick:
        instruction = "Jawablah secara instan dan sangat singkat dalam 1 sampai 2 kalimat saja."

    full_prompt = f"{instruction}\n\nPertanyaan: {question}"

    client = GroqClient()
    console.print(f"\n[bold cyan]Answer ({model_id}):[/bold cyan]")

    full_response = ""
    with Live(Markdown(""), refresh_per_second=10) as live:
        for chunk in client.stream_ask(full_prompt, model=model_id):
            full_response += chunk
            live.update(Markdown(full_response))


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """⚡ Zap: Gunakan 'zap ask' untuk memulai."""
    if ctx.invoked_subcommand is None:
        dashboard.main()

if __name__ == "__main__":
    app()
