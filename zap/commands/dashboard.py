import typer
import random
import os
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from dotenv import load_dotenv

load_dotenv()

app = typer.Typer(help="Show Zap Dashboard.")
console = Console()

ZAP_ASCII_2_0 = """
[bold yellow]░█████████    ░███    ░█████████    [/bold yellow]  ░██████        ░████   
[bold yellow]      ░██    ░██░██   ░██     ░██   [/bold yellow] ░██   ░██      ░██ ░██  
[bold yellow]     ░██    ░██  ░██  ░██     ░██   [/bold yellow]       ░██     ░██ ░████ 
[bold yellow]   ░███    ░█████████ ░█████████    [/bold yellow]   ░█████      ░██░██░██ 
[bold yellow]  ░██      ░██    ░██ ░██           [/bold yellow]  ░██          ░████ ░██ 
[bold yellow] ░██       ░██    ░██ ░██           [/bold yellow] ░██            ░██ ░██  
[bold yellow]░█████████ ░██    ░██ ░██           [/bold yellow] ░████████ ░██   ░████   
                                                             
"""

TIPS = [
    "Fokus nugas 25 menit? Ketik [bold cyan]zap timer 25[/bold cyan].",
    "Catat tugas baru: [bold cyan]zap todo add \"Kerjakan Laporan\"[/bold cyan].",
    "Cek IP kamu instan: [bold cyan]zap ip[/bold cyan].",
    "Lihat struktur folder yang bersih: [bold cyan]zap tree[/bold cyan].",
    "Ubah model default: [bold cyan]zap config set-model <nomor>[/bold cyan].",
    "Tanya mode Nerd: [bold cyan]zap ask \"apa itu docker?\" --nerd[/bold cyan].",
    "Lagi buru buru?: [bold cyan]zap ask \"apa itu python?\" --quick[/bold cyan].",
    "Malas buka translator?: [bold cyan]zap translate -t \"id\" \"how are you?\" [/bold cyan]."
]

FUN_FACTS = [
    "ZAP dikoding oleh Gemini karena perancangnya malas koding. shh, jangan kasih tau Floaty.",
    "ZAP lebih cepat dari kilat (kalau internet kamu lancar).",
    "ZAP ditenagai oleh Groq API yang super ngebut.",
    "Nama ZAP dipilih agar terdengar seperti suara petir.",
    "ZAP 2.0 sekarang mendukung 4 model kelas atas!",
    "ZAP dibuat karena Floaty malas buka browser, dia mau nya yang instant.",
    "ZAP translate memungkinkan kamu untuk translate ke bahasa apapun itu (bahkan bahasa biner!)",
    "Mau ZAP 3.0 rilis? Kirim saran dong ke floatycandy@gmail.com (Floaty gak tau aku share email pribadinya!)",
    "Kamu tau gak tool OCULUS? Bukan tool VR nya Meta.",
    "ZAP 1.0 adalah versi paling misterius! Bahkan saya tidak tau kapan dibuatnya.",
    "Saya takut lihat folder picture nya Floaty."
]

@app.callback(invoke_without_command=True)
def main():
    """Display the Zap 2.0 Dashboard with status and information"""
    env_path = Path(__file__).parent.parent / ".env"
    env_status = "[bold red]Belum Terkoneksi (Key Kosong)[/bold red]"
    current_model = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
    
    if env_path.exists():
        with open(env_path, "r") as f:
            content = f.read()
            if "GROQ_API_KEY=" in content and "your_groq_api_key" not in content:
                env_status = "[bold green]Sudah Terkoneksi (API OK)[/bold green]"

    # Header with ASCII Art & Lightning
    console.print(ZAP_ASCII_2_0)
    
    # Dashboard Info
    status_text = Text.assemble(
        ("⚡ Status: ", "bold"), (env_status, ""), 
        ("\n🤖 Model Aktif: ", "bold"), (f"[cyan]{current_model}[/cyan]", "")
    )
    
    dashboard_content = f"""
[bold cyan]Selamat Datang di Zap CLI 2.0![/bold cyan]
[italic dim]Gemini: {random.choice(FUN_FACTS)}[/italic dim]

{status_text}

[bold yellow]💡 Zap Tips:[/bold yellow]
{random.choice(TIPS)}


[bold blue]Saran:[/bold blue]
Jalankan [italic]zap --help[/italic] untuk melihat semua kemampuan saya.
"""
    
    console.print(Panel(dashboard_content.strip(), border_style="cyan", title="[bold]CENTRAL COMMAND[/bold]"))

if __name__ == "__main__":
    app()
