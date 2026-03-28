# FILE: specs/spec_master.md
# CM AI Assistant — Master Code Generation Protocol

## 1. GLOBAL CONTEXT
- **Project Root:** `~/aiui2`
- **Port Binding:** `0.0.0.0:5020`
- **Language Stack:** Python 3.10+, Flask 3.x, Vanilla JS, CSS3.
- **AI Engine:** Gemini 2.5 Flash via `google-generativeai`.

## 2. ARCHITECTURAL STANDARDS
- **Template Inheritance:** All HTML files MUST `{% extends "base.html" %}`.
- **Initialization:** `common.py` must programmatically create all directories on startup.
- **Pathing (Strict):**
    - `PROMPT_PATH`: `~/aiui2/prompts` (.md)
    - `DATA_PATH`: `~/aiui2/data` (.json)
    - `OUTPUT_PATH`: `~/aiui2/saved_outputs` (Subfolders: AI, Cooking, General)
    - `SECRETS_PATH`: `~/aiui2/secrets` (.env)

## 3. CODE GENERATION FORMAT
- Header Format: `# FILE: path/to/filename.ext`
- Docstrings: Replace Python triple-quotes (`"""`) with `#` single-line comments for parser safety.