import os
import typer
from pathlib import Path
from rich.tree import Tree
from rich.console import Console

app = typer.Typer(help="Display a clean directory tree.")
console = Console()

# Folder yang diabaikan
IGNORED = {".git", "__pycache__", "venv", "node_modules", ".env", ".pytest_cache", ".idea", ".vscode"}

# Pemetaan ekstensi ke emoji
FILE_ICONS = {
    ".py": "🐍",
    ".js": "📜",
    ".ts": "📘",
    ".html": "🌐",
    ".css": "🎨",
    ".json": "⚙️",
    ".md": "📝",
    ".txt": "📄",
    ".jpg": "🖼️",
    ".png": "🖼️",
    ".gif": "🎞️",
    ".mp4": "🎥",
    ".pdf": "📕",
    ".zip": "📦",
    ".rar": "📦",
    ".exe": "⚙️",
    ".sh": "🐚",
    ".env": "🔑",
    ".yaml": "🛠️",
    ".yml": "🛠️",
    ".sql": "🗄️",
    ".csv": "📊",
}

def get_file_icon(path: Path) -> str:
    """Mengembalikan emoji yang sesuai berdasarkan ekstensi file."""
    ext = path.suffix.lower()
    return FILE_ICONS.get(ext, "📄")

def walk_directory(directory: Path, tree: Tree):
    """Recursively build a tree of the directory content with icons and error handling."""
    try:
        # Sort: Folder dulu, baru File (berdasarkan abjad)
        paths = sorted(directory.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    except PermissionError:
        tree.add("[red]🚫 Access Denied[/red]")
        return
    except Exception as e:
        tree.add(f"[red]❌ Error: {str(e)}[/red]")
        return
    
    for path in paths:
        if path.name in IGNORED:
            continue
            
        try:
            if path.is_dir():
                branch = tree.add(f"[bold blue]📁 {path.name}[/bold blue]")
                walk_directory(path, branch)
            else:
                icon = get_file_icon(path)
                tree.add(f"{icon} {path.name}")
        except PermissionError:
            tree.add(f"[red]📁 {path.name} (Access Denied)[/red]")
        except Exception:
            continue

@app.callback(invoke_without_command=True)
def main(
    path: str = typer.Argument(".", help="Folder path to display"),
):
    """Display a visual tree with icons, ignoring junk and restricted folders."""
    directory = Path(path)
    if not directory.is_dir():
        console.print(f"[red]Error: {path} is not a directory.[/red]")
        return
        
    tree = Tree(f"[bold yellow]⚡ {directory.resolve().name}[/bold yellow]")
    walk_directory(directory, tree)
    console.print(tree)

if __name__ == "__main__":
    app()
