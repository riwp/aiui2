# FILE: 01_specs/spec_deployment.md
# CM AI Assistant — Deployment Specification

## 1. PROJECT STRUCTURE
- **Root:** `~/aiui2`
- **Folders:** `01_venv`, `01_specs`, `02_scripts`, `01_secrets`, `prompts`, `data`, `saved_outputs`.

## 2. SECRETS (READ-ONLY)
- **File:** `01_secrets/.env`
- **Strict Rule:** The build process must NEVER overwrite this file if it already exists.

## 3. AUTOMATION
- `02_scripts/setup.sh`: Venv and dependency installer.
- `02_scripts/build_repo.py`: Master builder.