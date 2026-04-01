# ⚡ Zap CLI 2.0

**Zap** adalah asisten produktivitas berbasis terminal yang ditenagai oleh **Groq AI**. Dibuat khusus untuk membantu mahasiswa dan developer koding lebih cepat, nugas lebih lancar, dan tetap fokus.

> *"ZAP dikoding oleh Gemini karena perancangnya malas koding, hehe."* — Fun Fact #1

---

## 🚀 Fitur Utama

### 🤖 AI Powered (via Groq)
- **`zap ask`**: Tanya apa saja ke LLM kelas atas (Llama 3.3, GPT-OSS 120B, Qwen, dll).
  - Mode: `--nerd` (Detail), `--compact` (1 Paragraf), `--quick` (1-2 Kalimat).
- **`zap summarize`**: Rangkum file teks atau dokumentasi panjang dalam hitungan detik.
- **`zap explain`**: Jelaskan baris kode atau pesan error yang membingungkan.
- **`zap shell`**: Ubah bahasa manusia jadi perintah terminal Bash/Zsh.
- **`zap translate`**: Terjemahkan teks antar bahasa langsung dari prompt.
- **`zap readme`**: Generate draft `README.md` otomatis berdasarkan struktur folder.

### 🛠️ Utility Tools (Non-AI, Super Cepat)
- **`zap timer`**: Timer Pomodoro dengan progress bar visual untuk jaga fokus.
- **`zap todo`**: Pengelola daftar tugas (To-Do List) simpel dan persisten.
- **`zap ip`**: Cek IP Lokal dan Publik kamu secara instan.
- **`zap tree`**: Lihat struktur folder cantik dengan icon emoji (auto-ignore folder sampah).
- **`zap dashboard`**: Pusat kendali dengan ASCII art, tips harian, dan status koneksi.

---

## 📦 Instalasi

1. **Clone Repository**:
   ```bash
   git clone https://github.com/username/Zap.git
   cd Zap
   ```

2. **Buat Virtual Environment** (Opsional tapi disarankan):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # atau
   venv\Scripts\activate     # Windows
   ```

3. **Instal Zap**:
   ```bash
   pip install -e .
   ```
   *Atau gunakan **pipx** agar bisa diakses global:* `pipx install --editable .`

---

## ⚙️ Konfigurasi

Sebelum mulai, kamu butuh API Key dari [Groq Console](https://console.groq.com/keys).

```bash
# Set API Key kamu
zap config set-key YOUR_GROQ_API_KEY

# Pilih model default favoritmu (1-4)
zap config set-model 2
```

---

## 💡 Contoh Penggunaan

```bash
# Tanya sesuatu dengan mode nerd (detail)
zap ask "Bagaimana cara kerja Docker?" --nerd

# Jalankan timer fokus 25 menit
zap timer 25 --task "Koding Tugas Besar"

# Tambahkan tugas baru
zap todo add "Kumpul Laporan Jam 12"

# Lihat struktur folder saat ini
zap tree
```

---

## 🛠️ Dibangun Dengan
- **Python 3.12+**
- **Typer**: Framework CLI modern.
- **Rich**: Untuk tampilan terminal yang estetik.
- **Groq SDK**: Akses LLM super cepat.

---

**Dibuat oleh [Nama Kamu] dengan bantuan Gemini AI.**  
*Bebas dikembangkan, bebas dibagikan!*
