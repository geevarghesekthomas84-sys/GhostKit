import sys
import json
import argparse
import urllib.request
import urllib.error

# Default local LLM configurations
# We'll try Ollama's API first, then standard OpenAI compatible (like Llamafile on port 8080)
OLLAMA_URL = "http://localhost:11434/api/generate"
# Llamafile/OpenAI local endpoint
OPENAI_COMPAT_URL = "http://localhost:8080/v1/chat/completions"

def query_ollama(prompt):
    data = {
        "model": "llama3", # default widely used model
        "prompt": f"You are a helpful cybersecurity analyst.\n\nUser: {prompt}\nAgent:",
        "stream": False
    }
    
    req = urllib.request.Request(OLLAMA_URL, json.dumps(data).encode('utf-8'))
    req.add_header('Content-Type', 'application/json')
    
    try:
        response = urllib.request.urlopen(req, timeout=30)
        result = json.loads(response.read().decode('utf-8'))
        return result.get('response', '')
    except Exception as e:
        return None

def query_openai_compat(prompt):
    data = {
        "messages": [
            {"role": "system", "content": "You are a helpful cybersecurity analyst."},
            {"role": "user", "content": prompt}
        ],
        "model": "local-model"
    }
    
    req = urllib.request.Request(OPENAI_COMPAT_URL, json.dumps(data).encode('utf-8'))
    req.add_header('Content-Type', 'application/json')
    
    try:
        response = urllib.request.urlopen(req, timeout=30)
        result = json.loads(response.read().decode('utf-8'))
        return result['choices'][0]['message']['content']
    except Exception as e:
        return None

def ask_llm(prompt):
    # Try Ollama first
    reply = query_ollama(prompt)
    if reply:
        return reply
    
    # Fallback to OpenAI compatible
    reply = query_openai_compat(prompt)
    if reply:
        return reply

    return "Error: Could not connect to any local LLM (tried Ollama on :11434 and Llamafile on :8080). Please ensure your LLM backend is running."

def interactive_mode():
    print("=========================================")
    print("  GhostKit AI Security Assistant (Local) ")
    print("=========================================")
    print("Type 'exit' or 'quit' to leave.")
    while True:
        try:
            user_input = input("\nGhostKit-AI> ")
            if user_input.strip().lower() in ['exit', 'quit']:
                break
            if not user_input.strip():
                continue
            
            print("\nThinking...")
            response = ask_llm(user_input)
            print("-" * 40)
            print(response.strip())
            print("-" * 40)
        except KeyboardInterrupt:
            break
        except EOFError:
            break

def analyze_input(text):
    prompt = f"""
Please analyze the following security scan output. It may contain network port states (Nmap) or web vulnerabilities (Nuclei).
Provide a clear, human-readable summary of what it means.
Highlight any open ports, specific vulnerabilities, or anomalies discovered.
Suggest practical steps for securing the findings.

--- SCAN OUTPUT TO ANALYZE ---
{text[:2000]} # Truncating to avoid massive token limits just in case
"""
    print("\n[+] Sending data to AI Assistant for analysis...")
    response = ask_llm(prompt)
    print("\n--- AI Analysis ---")
    print(response.strip())
    print("-------------------\n")

def main():
    parser = argparse.ArgumentParser(description="GhostKit AI Assistant")
    parser.add_argument("--interactive", action="store_true", help="Launch interactive chat mode")
    parser.add_argument("--analyze", type=str, help="Analyze text from a specific file")
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.analyze:
        try:
            with open(args.analyze, "r", encoding="utf-8") as f:
                content = f.read()
            analyze_input(content)
        except Exception as e:
            print(f"Error reading file {args.analyze}: {e}")
    else:
        # Check if stdin has data (piped from another command)
        if not sys.stdin.isatty():
            content = sys.stdin.read()
            # If not empty, analyze
            if content.strip():
                analyze_input(content)
            else:
                print("No output provided on stdin.")
        else:
            parser.print_help()

if __name__ == "__main__":
    main()
