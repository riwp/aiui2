import os
import re
import subprocess
import sys
from pathlib import Path

# --- CONFIGURATION ---
SOURCE_FILE = "100_repository_source.md"
VENV_PATH = Path("venv")
PYTHON_EXEC = VENV_PATH / "bin" / "python3" if os.name != "nt" else VENV_PATH / "Scripts" / "python.exe"

def build():
    # 1. Validation
    source_path = Path(SOURCE_FILE)
    if not source_path.exists():
        print(f"ERROR: {SOURCE_FILE} not found in the current directory.")
        sys.exit(1)

    print(f"Reading {SOURCE_FILE}...")
    with open(source_path, "r", encoding="utf-8") as f:
        data = f.read()

    # 2. Parsing Logic
    # Splits the block based on the # FILE: header pattern
    files = re.split(r'# FILE: ', data)
    
    print("--- Extracting Repository ---")
    for block in files:
        if not block.strip():
            continue
        
        lines = block.strip().split('\n')
        file_path = lines[0].strip()
        # Join the rest of the lines as the file content
        content = '\n'.join(lines[1:])
        
        # Create subdirectories if they don't exist
        os.makedirs(os.path.dirname(file_path) or '.', exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content.strip())
        
        print(f"  [+] {file_path}")

    # 3. Post-Extraction Automation
    if Path("setup.sh").exists():
        print("\n--- Running Automated Setup ---")
        # Ensure setup.sh is executable (Unix/Mac)
        if os.name != "nt":
            subprocess.run(["chmod", "+x", "setup.sh"], check=True)
        
        # Run the setup script
        subprocess.run(["./setup.sh"], shell=True, check=True)
        
        print("\n--- Extraction & Setup Complete ---")
        print(f"To start the server manually: source venv/bin/activate && python3 app.py")
        
        # Optional: Auto-launch the app if venv exists
        if PYTHON_EXEC.exists():
            print(f"Attempting to launch server on port 5020...")
            try:
                os.execv(str(PYTHON_EXEC), [str(PYTHON_EXEC), "app.py"])
            except Exception as e:
                print(f"Could not auto-launch: {e}")

if __name__ == "__main__":
    try:
        build()
    except KeyboardInterrupt:
        print("\nBuild interrupted by user.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")