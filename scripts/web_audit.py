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

def run_nuclei(target):
    print(f"\n[+] GhostKit Web Audit starting on: {target}")
    print("[+] Please wait, Nuclei is scanning. This may take a few minutes...\n")
    
    # Path to nuclei executable in our tools folder
    NUCLEI_PATH = os.path.join(SCRIPT_DIR, "..", "tools", "nuclei", "nuclei.exe")
    
    # Check if Nuclei exists in the tools folder
    if not os.path.exists(NUCLEI_PATH):
        # Fallback to system PATH nuclei
        NUCLEI_PATH = "nuclei"
        print("[i] Nuclei portable not found, attempting to use system Nuclei...")
    
    # -u: Target URL
    # -ni: No interactive (disable auto update prompts)
    # -silent: Only print findings
    command = [
        NUCLEI_PATH,
        "-u", target,
        "-ni",
        "-silent"
    ]
    
    try:
        # Run nuclei and capture output
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0 and len(result.stdout.strip()) == 0:
            print("[!] Nuclei encountered an error:")
            print(result.stderr)
            sys.exit(1)
            
        output = result.stdout.strip()
        if not output:
             print("=== NUCLEI RAW OUTPUT ===")
             print("No vulnerabilities or notable templates matched.")
             print("=========================\n")
             return
             
        print("=== NUCLEI RAW OUTPUT ===")
        print(output)
        print("=======================\n")
        
        # Pass output to AI Assistant
        ai_assistant.analyze_input(output)
        
    except FileNotFoundError:
        print("[!] Error: Nuclei executable not found.")
        print("[!] Ensure you have placed portable nuclei.exe into 'tools\\nuclei\\'")
        sys.exit(1)
    except Exception as e:
        print(f"[!] An unexpected error occurred: {e}")
        sys.exit(1)

def main():
    print("=========================================")
    print("      GhostKit Web Audit Module          ")
    print("=========================================")
    
    target = input("\nEnter target URL (e.g., https://example.com): ")
    if not target.strip():
        print("Invalid target.")
        sys.exit(0)
        
    run_nuclei(target.strip())

if __name__ == "__main__":
    main()
