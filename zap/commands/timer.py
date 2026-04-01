import typer
import time
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn
from rich.console import Console

app = typer.Typer(help="Simple Pomodoro Timer.")
console = Console()

@app.callback(invoke_without_command=True)
def main(
    minutes: int = typer.Argument(25, help="Jumlah menit untuk fokus"),
    task: str = typer.Option("Fokus Nugas", "--task", "-t", help="Nama tugas yang sedang dikerjakan"),
):
    """Jalankan timer fokus (Pomodoro). Default: 25 menit."""
    seconds = minutes * 60
    
    console.print(f"\n[bold green]⚡ Zap Focus Started:[/bold green] [cyan]{task}[/cyan]")
    console.print(f"[dim]Waktu: {minutes} menit[/dim]\n")

    with Progress(
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=None),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeRemainingColumn(),
        console=console,
    ) as progress:
        task_id = progress.add_task(task, total=seconds)
        
        while not progress.finished:
            progress.update(task_id, advance=1)
            time.sleep(1)
            
    console.print("\n[bold yellow]🎉 Waktu Habis! Istirahat sejenak ya.[/bold yellow]\n")
