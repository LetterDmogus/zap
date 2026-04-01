import typer
import socket
from urllib import request
from rich.console import Console
from rich.panel import Panel

app = typer.Typer(help="Check your IP addresses.")
console = Console()

@app.callback(invoke_without_command=True)
def main():
    """Display your local and public IP addresses."""
    # Get local IP
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        local_ip = "Unknown"

    # Get public IP
    try:
        with request.urlopen("https://api.ipify.org") as response:
            public_ip = response.read().decode("utf-8")
    except Exception:
        public_ip = "Unknown / Offline"

    info = f"""
[bold cyan]Local IP:[/bold cyan]  [white]{local_ip}[/white]
[bold green]Public IP:[/bold green] [white]{public_ip}[/white]
"""
    console.print(Panel(info.strip(), title="[bold]⚡ IP Address[/bold]", border_style="blue"))

if __name__ == "__main__":
    app()
