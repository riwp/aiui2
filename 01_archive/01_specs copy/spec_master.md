# FILE: 01_specs/spec_master.md
# CM AI Assistant — Master Code Generation Protocol

## 1. GLOBAL CONTEXT
- **Project Root:** `~/aiui2` (Resolved as `pathlib.Path.home() / 'aiui2'`)
- **Port Binding:** `0.0.0.0:5020`
- **Language Stack:** Python 3.10+, Flask 3.x, Vanilla JS, CSS3.
- **AI Engine:** Gemini 2.5 Flash via `google-generativeai`.

## 2. ARCHITECTURAL STANDARDS
- **Template Inheritance:** All HTML files MUST `{% extends "base.html" %}`.
- **Initialization:** `common.py` must call `ensure_infrastructure()` to create all directories.
- **Pathing (Strict):**
    - `SPEC_PATH`: `ROOT / '01_specs'`
    - `SCRIPTS_PATH`: `ROOT / '02_scripts'`
    - `VENV_PATH`: `ROOT / '01_venv'`
    - `SECRETS_PATH`: `ROOT / '01_secrets'`
    - `PROMPT_PATH`: `ROOT / 'prompts'`
    - `DATA_PATH`: `ROOT / 'data'`
    - `OUTPUT_PATH`: `ROOT / 'saved_outputs'`

## 3. CODE GENERATION FORMAT
- **Header Format:** `# FILE: path/to/filename.ext`
- **Docstrings:** Replace Python triple-quotes (`"""`) with `#` single-line comments for parser safety.
- **Path Resolution:** DO NOT use `__file__`. Always derive the project root using `pathlib.Path.home() / 'aiui2'`.