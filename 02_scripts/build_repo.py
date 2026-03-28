# FILE: /home/mfsli1/aiui2/02_scripts/build_repo.py
import os, sys, subprocess, re
from pathlib import Path

# --- BOOTSTRAP: FORCE VENV ---
ROOT = Path.home() / "aiui2"
VENV = ROOT / "01_venv"
V_PYTHON = VENV / "bin/python3"

# If not running in VENV, restart the script using the VENV python
if sys.executable != str(V_PYTHON) and V_PYTHON.exists():
    os.execv(str(V_PYTHON), [str(V_PYTHON)] + sys.argv)

def run_master_build():
    # Imports only happen AFTER the venv pivot
    from manifest_manager import bundle_specs, split_manifest
    from gemini_client import GeminiHelper

    print("--- [1/3] Generating Manifest ---")
    bundle_specs()
    manifest_path = ROOT / "02_scripts" / "master_context_manifest.md"
    
    print("--- [2/3] Requesting AI Synthesis ---")
    ai = GeminiHelper()
    prompt = f"Update the repository based on these specs. Use STRICT PROTOCOL:\n\n{manifest_path.read_text()}"
    raw_payload = ai.generate_insight(prompt)

    # Deterministic Regex Parser for Protocol Tags
    pattern = re.compile(
        rf'<<<FILE_START>>>\s*PATH:\s*(.*?)\n<<<CONTENT>>>\n(.*?)\n<<<FILE_END>>>',
        re.DOTALL
    )
    matches = pattern.findall(raw_payload)

    if not matches:
        print("[!] ABORT: AI failed protocol. No files extracted."); sys.exit(1)

    print(f"--- [3/3] Deploying {len(matches)} Files ---")
    subprocess.run(["sudo", "systemctl", "stop", "aiui2"], check=False)

    PROTECTED = [".env", "01_secrets", "build_repo.py", "gemini_client.py", "manifest_manager.py"]
    
    for path_str, content in matches:
        target_name = path_str.strip().replace('`', '')
        if any(p in target_name for p in PROTECTED) or "." not in target_name:
            continue
        
        target_path = ROOT / target_name
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Strip hallucinated markdown fences
        clean_code = re.sub(r'^```[a-zA-Z]*\n?|\n?```$', '', content.strip())
        target_path.write_text(clean_code, encoding='utf-8')
        print(f"  [+] Updated: {target_name}")

    split_manifest()
    subprocess.run("sudo systemctl restart aiui2", shell=True, check=False)
    print("\nSUCCESS: System Evolved.")

if __name__ == "__main__":
    run_master_build()