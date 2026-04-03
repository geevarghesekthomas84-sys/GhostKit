import subprocess
import sys
import os

# Ensure we can import the AI assistant
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.append(SCRIPT_DIR)

try:
    import ai_assistant
except ImportError:
    print("[!] Error: Could not import ai_assistant.py")
    sys.exit(1)

def run_nmap(target):
    print(f"\n[+] GhostKit Network Audit starting on: {target}")
    print("[+] Please wait, this may take a minute or two...\n")
    
    # Path to nmap executable in our tools folder
    NMAP_PATH = os.path.join(SCRIPT_DIR, "..", "tools", "nmap", "nmap.exe")
    
    # Check if Nmap exists in the tools folder
    if not os.path.exists(NMAP_PATH):
        # Fallback to system PATH nmap
        NMAP_PATH = "nmap"
        print("[i] Nmap portable not found, attempting to use system Nmap...")
    
    command = [
        NMAP_PATH,
        "-sV",           # Probe open ports to determine service/version info
        "--top-ports", "100",  # Scan top 100 ports for speed
        "-T4",           # Faster execution
        target
    ]
    
    try:
        # Run nmap and capture output
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0:
            print("[!] Nmap encountered an error:")
            print(result.stderr)
            sys.exit(1)
            
        output = result.stdout
        print("=== NMAP RAW OUTPUT ===")
        print(output)
        print("=======================\n")
        
        # Pass output to AI Assistant
        ai_assistant.analyze_input(output)
        
    except FileNotFoundError:
        print("[!] Error: Nmap executable not found.")
        print("[!] Ensure you have placed portable nmap into 'tools\\nmap\\'")
        sys.exit(1)
    except Exception as e:
        print(f"[!] An unexpected error occurred: {e}")
        sys.exit(1)

def main():
    print("=========================================")
    print("      GhostKit Network Audit Module      ")
    print("=========================================")
    
    target = input("\nEnter target IP or hostname (e.g., 192.168.1.1): ")
    if not target.strip():
        print("Invalid target.")
        sys.exit(0)
        
    run_nmap(target.strip())

if __name__ == "__main__":
    main()
