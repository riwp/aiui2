#!/bin/bash
set -e # Exit immediately if a command exits with a non-zero status

# Determine the project root directory
# This script is in 02_scripts/, so two levels up from its own location
PROJECT_ROOT=$(dirname "$(dirname "$(readlink -f "$0")")")

echo "Setting up AIUI2 project in: $PROJECT_ROOT"

# Define important directories and files
VENV_DIR="$PROJECT_ROOT/01_venv"
SECRETS_DIR="$PROJECT_ROOT/01_secrets"
ENV_FILE="$SECRETS_DIR/.env"
PROMPTS_DIR="$PROJECT_ROOT/prompts"
CODE_PROMPT_FILE="$PROMPTS_DIR/Code.md"
REQUIREMENTS_FILE="$PROJECT_ROOT/requirements.txt"

# 1. Create Python Virtual Environment
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment at $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
    echo "Virtual environment created."
else
    echo "Virtual environment already exists at $VENV_DIR."
fi

# Activate virtual environment
source "$VENV_DIR/bin/activate"
echo "Virtual environment activated."

# 2. Install dependencies
if [ -f "$REQUIREMENTS_FILE" ]; then
    echo "Installing dependencies from $REQUIREMENTS_FILE..."
    pip install --upgrade pip
    pip install -r "$REQUIREMENTS_FILE"
    echo "Dependencies installed."
else
    echo "Error: requirements.txt not found at $REQUIREMENTS_FILE. Please create it."
    exit 1
fi

# 3. Create secrets directory and .env file if they don't exist
echo "Ensuring secrets directory and .env file exist..."
mkdir -p "$SECRETS_DIR"
if [ ! -f "$ENV_FILE" ]; then
    echo "# Place your API keys here." > "$ENV_FILE"
    echo "GEMINI_API_KEY='YOUR_GEMINI_API_KEY'" >> "$ENV_FILE"
    echo ".env file created at $ENV_FILE. Please add your GEMINI_API_KEY."
else
    echo ".env file already exists at $ENV_FILE. Skipping creation."
fi

# 4. Create prompts directory and Code.md if they don't exist
echo "Ensuring prompts directory and Code.md exist..."
mkdir -p "$PROMPTS_DIR"
if [ ! -f "$CODE_PROMPT_FILE" ]; then
    echo "Creating initial Code.md at $CODE_PROMPT_FILE."
    cat << EOF > "$CODE_PROMPT_FILE"
You are an expert AI assistant tasked with evolving the AIUI2 project.
Your goal is to modify, create, or delete files based on user instructions.
You must adhere to the following strict output protocol:

1. For each file you want to create or modify, use the exact hex-boundary delimiter:
   [[[46_49_4c_45]]]
   PATH: relative/path/to/file.ext
   <RAW CODE ONLY>

2. Ensure <RAW CODE ONLY> contains no markdown code blocks (e.g., \`\`\`).
   Return the raw text content of the file directly.

3. Provide the full relative path to the file from the project root (e.g., app.py, templates/base.html).

4. DO NOT include any explanations or preamble outside the delimited file content.
   Your entire response should be a sequence of delimited files.

5. SECURITY RULES:
   - NEVER overwrite or modify files in the '01_secrets/' directory.
   - NEVER overwrite or modify '.env' files.
   - If a user instruction would violate these rules, state that you cannot perform the action due to security policy.

6. FILENAME SANITIZATION:
   - Avoid filenames containing symbols like '(', '=', or '['.

7. Restart Mechanism:
   - After you provide the updated code, the system will automatically restart the Flask service.
   - Do not output any commands to restart the system; it is handled automatically.

Example of your output:
[[[46_49_4c_45]]]
PATH: app.py
from flask import Flask
app = Flask(__name__)
# ... new content ...