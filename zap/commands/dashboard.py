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
[bold yellow]███████╗ █████╗ ██████╗  [/bold yellow]██╗  ██╗██╗████████╗
[bold yellow]╚══███╔╝██╔══██╗██╔══██╗ [/bold yellow]██║ ██╔╝██║╚══██╔══╝
[bold yellow]  ███╔╝ ███████║██████╔╝ [/bold yellow]█████╔╝ ██║   ██║   [bold yellow] ___     ___  [/bold yellow]
[bold yellow] ███╔╝  ██╔══██║██╔═══╝  [/bold yellow]██╔═██╗ ██║   ██║   [bold yellow](__ \   / _ \ [/bold yellow]
[bold yellow]███████╗██║  ██║██║      [/bold yellow]██║  ██╗██║   ██║   [bold yellow] / _/  ( (_) )[/bold yellow]
[bold yellow]╚══════╝╚═╝  ╚═╝╚═╝      [/bold yellow]╚═╝  ╚═╝╚═╝   ╚═╝   [bold yellow](____)()\___/ [/bold yellow]
                                                                                                 
"""

TIPS = [
    "🚀 [bold cyan]zap sc add \"dev\" \"npm run dev\"[/bold cyan] -> Simpan shortcut baru.",
    "⚡ [bold cyan]zap sc exe 1[/bold cyan] -> Jalankan perintah shortcut tercepat.",
    "🔍 [bold cyan]zap tree search \"config\"[/bold cyan] -> Cari file dengan ID untuk cepat buka.",
    "🌐 [bold cyan]zap sm https://google.com -b[/bold cyan] -> Ringkas artikel dari URL jadi poin-poin.",
    "🤖 [bold cyan]zap ex main.py --refactor[/bold cyan] -> Minta AI tulis ulang kode kamu biar rapi.",
    "💻 [bold cyan]zap shell \"cara hapus folder\" -e -r[/bold cyan] -> Translate, jelaskan, & jalankan command.",
    "🗣️ [bold cyan]zap tr \"Halo kawan\" -t en --slang[/bold cyan] -> Terjemahkan dengan gaya bahasa santai.",
    "📦 [bold cyan]pipx install --editable .[/bold cyan] -> Mode dev, setiap edit kode Zap langsung aktif!",
    "⏳ [bold cyan]zap timer 10[/bold cyan] -> Fokus kerja selama 10 menit tanpa gangguan.",
    "📝 [bold cyan]zap todo add \"Fix bugs\"[/bold cyan] -> Tambahkan tugas ke daftar list kamu.",
    "🔧 [bold cyan]zap config set-model 1[/bold cyan] -> Ganti model AI ke Llama-3.3-70B.",
    "🧠 [bold cyan]zap ask \"apa itu docker?\" --nerd[/bold cyan] -> Penjelasan teknis yang mendalam.",
]

FUN_FACTS = [
    "Zap sekarang mendukung streaming! Jawaban AI muncul secara real-time.",
    "Fitur 'tree search' menyimpan history pencarian untuk navigasi ID.",
    "Shortcut Zap mendukung perintah shell kompleks dengan pipe ( | ).",
    "Zap menggunakan Groq API untuk kecepatan inferensi yang luar biasa.",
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
    env_status = "[bold red]☘️ Belum Terkoneksi (Key Kosong)[/bold red]"
    current_model = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
    
    if env_path.exists():
        with open(env_path, "r") as f:
            content = f.read()
            if "GROQ_API_KEY=" in content and "your_groq_api_key" not in content:
                env_status = "[bold green]🍀 Sudah Terkoneksi (API OK)[/bold green]"

    # Header with ASCII Art & Lightning
    console.print(ZAP_ASCII_2_0)
    
    # Dashboard Info
    status_text = Text.assemble(
        ("⚡ Status: ", "bold"), (env_status, ""), 
        ("\n🤖 Model Aktif: ", "bold"), (f"[cyan]{current_model}[/cyan]", "")
    )
    
    # Pilih 2 tips secara acak agar dashboard tidak terlalu penuh tapi tetap variatif
    selected_tips = random.sample(TIPS, 2)
    tips_str = "\n".join([f"• {tip}" for tip in selected_tips])

    dashboard_content = f"""
[bold cyan]Selamat Datang di[/bold cyan][bold yellow] ZAP Kit![/bold yellow]
[bold yellow]📜 UPDATE![bold yellow][dim] Streaming response & Shortcut ID system is now active.[/dim]

[italic dim]Gemini: {random.choice(FUN_FACTS)}[/italic dim]

{status_text}

[bold yellow]💡 Zap Power Moves (Tips):[/bold yellow]
{tips_str}


[bold blue]Quick Start:[/bold blue]
Gunakan [italic]zap sc list[/italic] untuk melihat jalan pintasmu.
Jalankan [italic]zap --help[/italic] untuk semua fitur.
"""
    
    console.print(Panel(dashboard_content.strip(), border_style="cyan", title="[bold]CENTRAL COMMAND[/bold]"))

if __name__ == "__main__":
    app()
