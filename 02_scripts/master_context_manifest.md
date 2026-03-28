# PROJECT CONTEXT MANIFEST

## START_FILE: spec_backend.md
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
## END_FILE: spec_backend.md

## START_FILE: spec_deployment.md
# CM AI Assistant — Deployment Specification

## 1. PROJECT STRUCTURE
- **Root:** `~/aiui2`
- **Folders:** `01_venv`, `01_specs`, `02_scripts`, `01_secrets`, `prompts`, `data`, `saved_outputs`.

## 2. SECRETS (READ-ONLY)
- **File:** `01_secrets/.env`
- **Strict Rule:** The build process must NEVER overwrite this file. It is permanent infrastructure.

## 3. AUTOMATION
- `02_scripts/setup.sh`: Venv and dependency installer.
- `02_scripts/build_repo.py`: Master builder and Hex-Boundary deployment engine.
- `02_scripts/manifest_manager.py`: Context aggregator for code evolution (replaced bundle_specs.py).
- **Service:** `aiui2.service` managed via systemd.
## END_FILE: spec_deployment.md

## START_FILE: spec_features.md
# CM AI Assistant — Feature Modules

## 1. PROMPT LIBRARY
- **Action:** Full CRUD for `.md` files in `~/aiui2/prompts`.

## 2. BOXING DRILLS TRACKER
- **Storage:** `data/boxing_drills.json`.
- **Fields:** Category, Title, URL, Comments.
- **UI:** JS-based filtering/sorting and inline editing.

## 3. OUTPUT BROWSER
- **Logic:** Scan `saved_outputs/` subfolders: `AI`, `Cooking`, `General`. 
- **Display:** Sort files by timestamp (newest first).

## 4. CODE EVOLUTION (SELF-UPDATE)
- **System Prompt:** Uses `/prompts/Code.md`.
- **Objective:** User describes changes; system re-bundles manifest, rebuilds source, and restarts service.
## END_FILE: spec_features.md

## START_FILE: spec_files.md
# CM AI Assistant — Required Output Manifest

## 1. PYTHON BACKEND
- `app.py`: Main Flask application with `/code` and `/run_enhancement` routes.
- `common.py`: Pathing (Path.home() / 'aiui2'), Infrastructure, and Output logic.
- `gemini_client.py`: AI client wrapper with multi-model quota failover.
- `02_scripts/manifest_manager.py`: Utility to generate the manifest.

## 2. FRONTEND TEMPLATES (Jinja2)
- `templates/base.html`: Includes "Evolution" menu item.
- `templates/index.html`
- `templates/manage_prompts.html`
- `templates/boxing_drills.html`
- `templates/view_outputs.html`
- `templates/code.html`: Evolution interface.

## 3. ASSETS & CONFIG
- `static/styles.css`
- `requirements.txt`
- `prompts/Code.md`: Base system prompt for evolution engine.
## END_FILE: spec_files.md

## START_FILE: spec_master.md
# CM AI Assistant — Master Code Generation Protocol
- Project Root: ~/aiui2
- Port: 5020
- Host: 0.0.0.0
- Debug Mode: True
- Reloader: False (use_reloader=False)
- AI Engine: gemini-1.5-flash
- Delimiter: <<<FILE_START>>>
- Pathing Strategy: Absolute (Path.home() / "aiui2")
- Script Directory: 02_scripts/ (Appended to sys.path via script injection)
- Safety: BLOCK_NONE (for AI generation)
- Self-Update: Enabled via /run_enhancement
## END_FILE: spec_master.md

## START_FILE: spec_ui.md
# CM AI Assistant — UI/UX Design System (Ruggedized Cockpit)

## 1. VISUAL IDENTITY
- **Palette:** Primary: `#1A73E8`, Background: `#F0F2F5`, Surface: `#FFFFFF`.
- **Elevation:** Material-style card shadows: `0 1px 3px rgba(0,0,0,0.12)`.

## 2. COMPONENT RULES
- **Sticky Navbar:** 64px height. Navigation links MUST NOT wrap. Include icons for all menu items.
- **Evolution UI:** Large 16px font-size textarea for instruction entry; prominent "Run Evolution" button with loading state.
- **Tap Targets:** Min 48px height.
- **Layout:** Max-width 900px centered container.
## END_FILE: spec_ui.md
