#!/bin/bash

# Exit on any error
set -e 

TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S")
COMMIT_MESSAGE="update: $TIMESTAMP"

# ---------------------------------------------------------
# 1. ENSURE .gitignore EXISTS (Crucial for this project)
# ---------------------------------------------------------
if [ ! -f .gitignore ]; then
  echo "Creating .gitignore to protect secrets and venv..."
  cat <<EOF > .gitignore
01_venv/
01_secrets/
.env
__pycache__/
*.pyc
.DS_Store
latest_update.txt
EOF
fi

# ----------------------------
# 2. ENSURE REPO EXISTS LOCALLY
# ----------------------------
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "🚀 Initializing new Git repository for aiui2..."
  git init
  git checkout -b main
fi

# ----------------------------
# 3. DETECT/SET BRANCH
# ----------------------------
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "main")

# ----------------------------
# 4. CHECK/SET REMOTE (GitHub)
# ----------------------------
REMOTE_URL=$(git remote get-url origin 2>/dev/null || echo "")

if [ -z "$REMOTE_URL" ]; then
  echo "⚠️ No remote found. Creating GitHub repo via 'gh' CLI..."
  
  # Check if gh cli is installed
  if ! command -v gh &> /dev/null; then
      echo "❌ Error: 'gh' (GitHub CLI) is not installed. Please install it or set remote manually."
      exit 1
  fi

  REPO_NAME=$(basename "$PWD")
  gh repo create "$REPO_NAME" --source=. --public --push
  echo "✅ Remote created and initial push successful."
  exit 0
fi

# ----------------------------
# 5. STAGE AND COMMIT
# ----------------------------
echo "📦 Staging changes..."
git add .

if git diff --cached --quiet; then
  echo "✨ No changes to commit."
else
  echo "💾 Committing: $COMMIT_MESSAGE"
  git commit -m "$COMMIT_MESSAGE"
fi

# ----------------------------
# 6. PUSH
# ----------------------------
UPSTREAM=$(git rev-parse --abbrev-ref --symbolic-full-name @{u} 2>/dev/null)

if [ -z "$UPSTREAM" ]; then
  echo "🛰️ Setting upstream to origin/$CURRENT_BRANCH"
  git push --set-upstream origin "$CURRENT_BRANCH"
else
  echo "⬆️ Pushing to $UPSTREAM"
  git push
fi

echo "✅ Git Sync Complete!"