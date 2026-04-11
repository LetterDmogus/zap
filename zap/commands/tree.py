import os
import typer
import json
from pathlib import Path
from rich.tree import Tree
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Display a clean directory tree and search files.")
console = Console()

# File untuk menyimpan history pencarian terakhir (untuk fitur ID)
HISTORY_FILE = Path.home() / ".zap_tree_history.json"

# Folder yang diabaikan
IGNORED = {".git", "__pycache__", "venv", "node_modules", ".env", ".pytest_cache", ".idea", ".vscode", "build", "dist"}

# Pemetaan ekstensi ke emoji (sama seperti sebelumnya)
FILE_ICONS = {
    # Programming / scripting
    ".py": "🐍", ".js": "📜", ".ts": "📘", ".java": "☕", ".c": "🔧", ".cpp": "⚙️",
    ".cs": "🎯", ".go": "🐹", ".rs": "🦀", ".php": "🐘", ".rb": "💎", ".swift": "🕊️",
    ".kt": "🟣", ".kts": "🟣", ".m": "📱", ".mm": "📱", ".scala": "🔺", ".dart": "🎯",
    ".lua": "🌙", ".pl": "🐪", ".sh": "🐚", ".bat": "🖥️", ".ps1": "💙",

    # Web / frontend
    ".html": "🌐", ".htm": "🌐", ".css": "🎨", ".scss": "🎨", ".sass": "🎨",
    ".less": "🎨", ".jsx": "⚛️", ".tsx": "⚛️", ".vue": "💚", ".svelte": "🔥",

    # Config / data
    ".json": "⚙️", ".yaml": "🛠️", ".yml": "🛠️", ".toml": "🔩", ".ini": "📋",
    ".env": "🔑", ".cfg": "⚙️", ".conf": "⚙️", ".lock": "🔒",

    # Documentation / text
    ".md": "📝", ".txt": "📄", ".rst": "📚", ".log": "📜", ".rtf": "📄",

    # Images
    ".jpg": "🖼️", ".jpeg": "🖼️", ".png": "🖼️", ".gif": "🎞️", ".bmp": "🖼️",
    ".svg": "🧩", ".webp": "🖼️", ".ico": "🔳", ".tiff": "🖼️",

    # Audio
    ".mp3": "🎵", ".wav": "🔊", ".flac": "🎶", ".aac": "🎧", ".ogg": "🎼",
    ".m4a": "🎧",

    # Video
    ".mp4": "🎬", ".mkv": "🎥", ".avi": "📽️", ".mov": "🎞️", ".wmv": "📺",
    ".webm": "🎬",

    # Archives / compressed
    ".zip": "🗜️", ".tar": "📦", ".gz": "🗜️", ".bz2": "🗜️", ".xz": "🗜️",
    ".7z": "🗜️", ".rar": "📦",

    # Documents
    ".pdf": "📕", ".doc": "📘", ".docx": "📘", ".xls": "📊", ".xlsx": "📊",
    ".ppt": "📽️", ".pptx": "📽️", ".odt": "📄", ".ods": "📊", ".odp": "📽️",

    # Databases
    ".sql": "🗄️", ".db": "🗃️", ".sqlite": "🗃️", ".sqlite3": "🗃️",

    # Executables / binaries
    ".exe": "⚡", ".msi": "📦", ".bin": "💾", ".apk": "📱", ".ipa": "🍎",
    ".app": "📱", ".deb": "📦", ".rpm": "📦",

    # Fonts
    ".ttf": "🔤", ".otf": "🔤", ".woff": "🔤", ".woff2": "🔤",

    # Design / creative
    ".psd": "🖌️", ".ai": "🎨", ".fig": "🧩", ".sketch": "✏️", ".xd": "🧿",

    # Version control / dev tools
    ".gitignore": "🙈", ".gitattributes": "🔧", ".dockerignore": "🐳",
    ".dockerfile": "🐳", ".makefile": "🛠️",

    # Misc
    ".csv": "📑", ".tsv": "📑", ".ics": "📅", ".bak": "♻️", ".tmp": "⏳",
    ".swp": "✏️", ".cache": "🧠",
}

def get_file_icon(path: Path) -> str:
    ext = path.suffix.lower()
    return FILE_ICONS.get(ext, "📄")

def walk_directory(directory: Path, tree: Tree):
    try:
        paths = sorted(directory.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    except PermissionError:
        return
    
    for path in paths:
        if path.name in IGNORED:
            continue
        if path.is_dir():
            branch = tree.add(f"[bold blue]📁 {path.name}[/bold blue]")
            walk_directory(path, branch)
        else:
            icon = get_file_icon(path)
            tree.add(f"{icon} {path.name}")

@app.command()
def search(
    query: str = typer.Argument(..., help="Search term for files or folders"),
    path: str = typer.Option(".", "--path", "-p", help="Root directory to search in"),
):
    """Search for files/folders and provide IDs for quick access."""
    root = Path(path).resolve()
    results = []
    
    with console.status(f"[bold yellow]Searching for '{query}' in {root}...[/bold yellow]"):
        for p in root.rglob(f"*{query}*"):
            # Filter ignored folders
            if any(part in IGNORED for part in p.parts):
                continue
            results.append(p)
    
    if not results:
        console.print(f"[red]No results found for '{query}'.[/red]")
        return

    # Simpan hasil ke history file agar bisa diakses lewat ID nanti
    history_data = {str(i+1): str(res) for i, res in enumerate(results)}
    with open(HISTORY_FILE, "w") as f:
        json.dump(history_data, f)

    table = Table(title=f"Search Results for '{query}'", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Type", width=6)
    table.add_column("Name", style="cyan")
    table.add_column("Suggested Command", style="green")

    for i, res in enumerate(results):
        res_id = i + 1
        is_dir = res.is_dir()
        res_type = "DIR 📁" if is_dir else "FILE 📄"
        
        # Suggested command
        rel_path = os.path.relpath(res, os.getcwd())
        cmd = f"cd {rel_path}" if is_dir else f"cat {rel_path}"
        
        table.add_row(str(res_id), res_type, res.name, cmd)

    console.print(table)
    console.print(f"\n[dim]Tip: Use [bold]zap tree open <ID>[/bold] to jump or view.[/dim]")

@app.command()
def open_id(
    res_id: str = typer.Argument(..., help="ID from the last search result"),
):
    """Open or jump to a path using its ID from the last search."""
    if not HISTORY_FILE.exists():
        console.print("[red]No search history found. Run 'zap tree search' first.[/red]")
        return
    
    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)
    
    path_str = history.get(res_id)
    if not path_str:
        console.print(f"[red]Invalid ID: {res_id}.[/red]")
        return
    
    path = Path(path_str)
    if path.is_dir():
        console.print(f"[bold green]Path found! Run this to jump:[/bold green]")
        console.print(f"cd {path}")
    else:
        console.print(f"[bold cyan]Opening file: {path.name}[/bold cyan]")
        # Gunakan 'cat' atau editor default
        os.system(f"cat {path}")

@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    path: str = typer.Option(".", "--path", "-p", help="Folder path to display"),
):
    """Display a visual tree with icons (default command)."""
    if ctx.invoked_subcommand is not None:
        return
        
    directory = Path(path)
    if not directory.is_dir():
        console.print(f"[red]Error: {path} is not a directory.[/red]")
        return
        
    tree = Tree(f"[bold yellow]⚡ {directory.resolve().name}[/bold yellow]")
    walk_directory(directory, tree)
    console.print(tree)

if __name__ == "__main__":
    app()
