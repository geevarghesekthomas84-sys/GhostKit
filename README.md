# GhostKit 👻: The Portable Security Suite

GhostKit is a lightweight "Bat-belt" of cybersecurity tools designed to run entirely from a USB flash drive. It includes portable versions of essential auditing tools along with a local AI Security Assistant that can analyze findings and explain complex concepts entirely offline.

## Project Structure

```
GhostKit/
├── GhostKit.bat              # Main launcher menu
├── setup.ps1                 # Environment bootstrapper
├── README.md                 # This file
├── scripts/
│   ├── ai_assistant.py       # AI interaction and log analysis engine
│   └── network_audit.py      # Automated nmap scanner + AI inference
├── models/                   # Location for LLM models (e.g., llamafile (.gguf), LM Studio, Ollama, etc.)
└── tools/
    ├── python/               # Embedded portable Python 3.11 environment
    ├── nmap/                 # Place portable nmap here
    ├── nuclei/               # Place portable nuclei here
    └── wireshark/            # Place portable Wireshark here
```

## Setup Instructions

Since GhostKit is designed to be fully portable and independent of the host machine, you will need to prepare the USB drive on a machine with internet access before deployment:

1. **Bootstrap Core Environment**: Run `GhostKit.bat` and select **Option 1 ("Setup Environment")**. This will download the Portable Python environment and create the necessary folder structure.
2. **Download Nmap Portable**:
   - Download the Windows zip from [nmap.org](https://nmap.org/download.html).
   - Extract the contents so that the `nmap.exe` file is located exactly at `tools/nmap/nmap.exe`.
3. **Download Nuclei Portable**:
   - Download the precompiled Windows `.zip` binary from the [ProjectDiscovery GitHub Releases](https://github.com/projectdiscovery/nuclei/releases).
   - Extract and place `nuclei.exe` exactly at `tools/nuclei/nuclei.exe`.
4. **Download Wireshark Portable**:
   - Download Wireshark Portable from [PortableApps.com](https://portableapps.com/apps/internet/wireshark_portable).
   - Install/extract it into `tools/wireshark/`.
4. **Configure Local LLM**: 
   - By default, the `ai_assistant.py` expects either an **Ollama** instance running on `localhost:11434` or a standard **OpenAI-compatible** server (like Llamafile or LM Studio) on `localhost:8080`.
   - For a truly portable offline setup, place your models inside the `models/` directory. You can use:
     - **[llamafile](https://github.com/Mozilla-Ocho/llamafile/releases)**: Download a standalone executable (e.g., `Meta-Llama-3-8B-Instruct.Q4_K_M.llamafile`), place it in `models/`, and run it to spin up the local `:8080` API.
     - **[LM Studio](https://lmstudio.ai/)**: Store your `.gguf` models in `models/` and load them into a portable installation of LM Studio, starting its local server on `:8080`.
     - **[Ollama](https://ollama.com/)**: Serve models from `models/` using an Ollama instance running on `:11434`.

## Usage

Simply run `GhostKit.bat` to launch the suite.

- **Run AI-Assisted Network Audit**: Prompts for a target IP/hostname, scans it using Nmap, and feeds the raw results into the AI assistant to summarize vulnerabilities and provide security recommendations.
- **Run AI-Assisted Web Audit (Nuclei)**: Prompts for a target URL and runs the Nuclei vulnerability scanner without active updates, piping the findings directly to the AI assistant for evaluation.
- **Launch Wireshark**: Opens the portable packet analyzer.
- **Interactive AI Security Assistant**: Starts a local chat session with your offline LLM to help draft non-malicious security scripts, explain concepts, or manually analyze copied logs.

### Security & Ethics Warning
*GhostKit is designed for ethical hacking, vulnerability assessment of owned networks, and educational purposes. Do not use without explicit authorization.*
