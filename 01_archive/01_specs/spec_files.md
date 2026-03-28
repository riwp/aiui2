
# FILE: specs/spec_files.md
# CM AI Assistant — Required Output Manifest

## 1. PYTHON BACKEND
- `app.py`: Flask routing and API endpoints.
- `common.py`: Pathing, FS initialization, and scraping logic.
- `gemini_helper.py`: AI client wrapper for Gemini 2.5 Flash.

## 2. FRONTEND TEMPLATES (Jinja2)
- `templates/base.html`: Global wrapper and persistent nav.
- `templates/index.html`: AI Assistant / Ingestion UI.
- `templates/manage_prompts.html`: Prompt Library UI.
- `templates/boxing_drills.html`: Tracker UI with sorting table.
- `templates/view_outputs.html`: Output file browser.

## 3. STATIC ASSETS & CONFIG
- `static/styles.css`: Material Design CSS + Mobile Media Queries.
- `requirements.txt`: Package list (flask, google-generativeai, etc).
- `setup.sh`: Bash script for venv and dir initialization.