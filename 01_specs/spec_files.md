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