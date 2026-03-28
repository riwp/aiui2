# CM AI Assistant — Backend API & Logic Specification

## 1. CODE EVOLUTION PROTOCOL (STRICT)
- **Required Format:** The AI MUST output files using this exact structure:
    <<<FILE_START>>>
    PATH: relative/path/to/file.ext
    <<<CONTENT>>>
    <RAW CODE ONLY>
    <<<FILE_END>>>

## 2. PYTHON ENVIRONMENT & PATHING (MANDATORY)
Every Python file generated MUST include this exact block at the very top:
```python
import sys
from pathlib import Path
ROOT = Path.home() / "aiui2"
if str(ROOT / "02_scripts") not in sys.path:
    sys.path.append(str(ROOT / "02_scripts"))

3. FLASK & MODULE IMPORT RULES (CRITICAL)
Banned Flask Imports: NEVER import render_request or render_response.

Allowed Flask Imports: Only use Flask, render_template, request, jsonify, redirect, url_for, send_from_directory.

Module Import Rule: When importing from common.py, do NOT re-import ROOT (as it is already defined in the header).

Example Header: ```python
from flask import Flask, render_template, request, jsonify, redirect, url_for
from common import DATA_DIR, PROMPTS_DIR, OUTPUTS_DIR, load_drills, save_drills


4. SERVER EXECUTION RULES
Endpoint Sync: Function names MUST match these exactly to prevent BuildErrors:

/ -> def index()

/code -> def code_evolution()

/manage_prompts -> def manage_prompts()

/boxing_drills -> def boxing_drills()

/view_outputs -> def view_outputs()

Run Command: The app.run call MUST be:
app.run(host="0.0.0.0", port=5020, debug=True, use_reloader=False)

5. SAFETY & PROTECTED FILES
NEVER overwrite: .env, 01_secrets/, build_repo.py, gemini_client.py, or manifest_manager.py.