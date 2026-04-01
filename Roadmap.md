# ⚡ Zap Project Roadmap

Proyek Zap adalah sekumpulan utility tool berbasis CLI yang ditenagai oleh Groq API (LLM) untuk meningkatkan produktivitas pengembangan.

## 🚀 Phase 1: Foundation & MVP
- [ ] Inisialisasi projek Python (Typer, Rich, Python-dotenv).
- [ ] Setup Groq API Client (Logika dasar request).
- [ ] **Zap Ask**: Implementasi command pertama untuk tanya jawab umum.
- [ ] Pengaturan konfigurasi API Key (`zap config set-key`).

## 📄 Phase 2: Text & Context Utilities
- [ ] **Zap Summarize**: Merangkum isi file lokal (txt, md, log) atau URL.
- [ ] **Zap Translate**: Terjemahan teks antar bahasa lewat terminal.
- [ ] **Zap Explain**: Menjelaskan file kode atau error message yang panjang.

## 💻 Phase 3: Developer Productivity
- [ ] **Zap Commit**: Automasi pesan commit berdasarkan `git diff`.
- [ ] **Zap Refactor**: Saran perbaikan kode untuk file yang dipilih.
- [ ] **Zap Readme**: Generate dokumentasi README.md otomatis.

## 🐚 Phase 4: System & Integration
- [ ] **Zap Shell**: Mengubah bahasa natural menjadi perintah Bash/Zsh.
- [ ] Riwayat percakapan (History) untuk context yang lebih baik.
- [ ] Support format output (Markdown rendering di terminal).

## 📦 Phase 5: Distribution
- [ ] Packaging (PyPI ready atau executable).
- [ ] CI/CD untuk testing otomatis.
