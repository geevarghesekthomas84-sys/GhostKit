# Changelog

All notable changes to **GhostKit** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.1.0] - 2026-04-03

### Added
- 🔎 **Web Vulnerability Scanner** (`scripts/web_audit.py`) — Nuclei-powered offline web audit with AI-assisted result analysis
- 🌐 New menu option in `GhostKit.bat` for web auditing (Option 3)
- 📋 Expanded `README.md` with animated header, badges, workflow diagram, and usage examples

### Changed
- 🤖 Updated `ai_assistant.py` analysis prompt to handle both Nmap (network) and Nuclei (web) scan outputs
- 📦 `tools/` directory now includes a `nuclei/` placeholder with setup instructions

---

## [1.0.0] - 2026-04-03

### Added
- 🚀 `GhostKit.bat` — Main interactive menu launcher for the portable suite
- ⚙️  `setup.ps1` — One-click bootstrapper that downloads embedded Python 3.11 (no host install needed)
- 🤖 `scripts/ai_assistant.py` — Offline AI Security Assistant supporting Ollama (`:11434`) and OpenAI-compatible APIs (`:8080`, e.g., Llamafile, LM Studio)
- 🌐 `scripts/network_audit.py` — Nmap wrapper with automatic AI-assisted result interpretation
- 📁 `models/` — Designated folder for local LLM models (`.gguf`, llamafile, Ollama, LM Studio)
- 📁 `tools/` — Designated folder for portable security binaries (Nmap, Wireshark, Nuclei)
- 📖 `README.md` — Full project documentation with setup guide and usage instructions
- 🚫 `.gitignore` — Excludes `tools/` and `models/` binaries from version control

---

*More features coming soon — PCAP analysis, secrets scanning, and a Blue Team rules generator.*
