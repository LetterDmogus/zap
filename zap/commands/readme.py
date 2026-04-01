import typer
import os
from rich.console import Console
from rich.markdown import Markdown
from zap.api import GroqClient

app = typer.Typer(help="Generate a README.md draft for the current directory.")
console = Console()

@app.callback(invoke_without_command=True)
def main():
    """Analyze the directory structure and generate a README.md draft."""
    files = []
    for root, dirs, filenames in os.walk("."):
        # Basic filter to avoid deep node_modules, .git, etc.
        if any(ignored in root for ignored in [".git", "node_modules", "__pycache__", "venv"]):
            continue
        for f in filenames:
            files.append(os.path.join(root, f))
        if len(files) > 100: # Limit files for prompt context
            break
            
    project_structure = "\n".join(files)
    prompt = (
        "Based on the following directory and file structure, generate a comprehensive "
        "and professional README.md draft including introduction, features, "
        "installation instructions, and how to use it:\n\n"
        f"{project_structure}"
    )
    
    client = GroqClient()
    with console.status("[bold green]Zap is generating README.md...[/bold green]"):
        readme = client.ask(prompt)
    
    console.print("\n[bold green]Generated README.md Draft:[/bold green]")
    console.print(Markdown(readme))
