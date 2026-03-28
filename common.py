import sys
from pathlib import Path
ROOT = Path.home() / "aiui2"
if str(ROOT / "02_scripts") not in sys.path:
    sys.path.append(str(ROOT / "02_scripts"))

import json
import os

# Directories
DATA_DIR = ROOT / "data"
PROMPTS_DIR = ROOT / "prompts"
OUTPUTS_DIR = ROOT / "saved_outputs"

for d in [DATA_DIR, PROMPTS_DIR, OUTPUTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

DRILLS_FILE = DATA_DIR / "boxing_drills.json"

def load_drills():
    if not DRILLS_FILE.exists():
        return []
    try:
        with open(DRILLS_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_drills(drills):
    with open(DRILLS_FILE, 'w') as f:
        json.dump(drills, f, indent=4)

def get_outputs():
    outputs = []
    subfolders = ['AI', 'Cooking', 'General']
    for sub in subfolders:
        path = OUTPUTS_DIR / sub
        if path.exists():
            for f in path.iterdir():
                if f.is_file():
                    outputs.append({
                        "category": sub,
                        "name": f.name,
                        "path": f"{sub}/{f.name}",
                        "mtime": f.stat().st_mtime
                    })
    # Sort by timestamp newest first
    outputs.sort(key=lambda x: x['mtime'], reverse=True)
    return outputs