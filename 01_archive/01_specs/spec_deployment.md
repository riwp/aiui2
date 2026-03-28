# FILE: 01_specs/spec_deployment.md
# CM AI Assistant — Deployment Specification

## 1. PROJECT STRUCTURE
- **Environment:** `01_venv/`
- **Specifications:** `01_specs/`
- **Automation:** `02_scripts/`
- **Secrets:** `01_secrets/` (Contains .env file)

## 2. SECRETS MANAGEMENT
- Required File: `01_secrets/.env`
- Required Key: `GEMINI_API_KEY`

## 3. DIRECTORY INITIALIZATION
- Pre-create: `01_specs/`, `02_scripts/`, `01_secrets/`, `prompts/`, `data/`.
- Pre-create outputs: `saved_outputs/{AI,Cooking,General}`.

## 4. BUILD REGENERATION
- Uses `02_scripts/build_repo.py` to bootstrap `01_venv`, bundle specs, and regenerate application source.