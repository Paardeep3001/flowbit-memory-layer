#!/usr/bin/env bash
set -euo pipefail

USAGE="Usage: $0 <repo-name> [github-user-or-org] [public|private]"

if [ "$#" -lt 1 ]; then
  echo "$USAGE"
  exit 1
fi

REPO_NAME=$1
GH_USER=${2:-}
VISIBILITY=${3:-public}

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

echo "Preparing git repo in $ROOT_DIR"

if command -v gh >/dev/null 2>&1; then
  echo "Found GitHub CLI (gh). Creating repository using gh..."
  if [ -n "$GH_USER" ]; then
    gh_repo_arg="${GH_USER}/${REPO_NAME}"
  else
    gh_repo_arg="$REPO_NAME"
  fi
  gh repo create "$gh_repo_arg" --$VISIBILITY --source=. --remote=origin --push --confirm
  echo "Repository created and pushed to GitHub: $gh_repo_arg"
else
  echo "GitHub CLI 'gh' not found. Initializing local git repository and printing manual commands." 
  if [ ! -d .git ]; then
    git init
    git add .
    git commit -m "Initial commit: add memory layer demo"
    git branch -M main
  else
    echo "Existing git repository detected; will use current remotes if present."
  fi

  if [ -n "$GH_USER" ]; then
    echo "Run the following commands to create the remote and push (replace PASSWORD/SSH as appropriate):"
    echo "  git remote add origin git@github.com:${GH_USER}/${REPO_NAME}.git"
    echo "  git push -u origin main"
  else
    echo "No GitHub user/org provided. Use these commands after creating a remote on GitHub:"
    echo "  # create a repo on github.com named ${REPO_NAME}"
    echo "  git remote add origin git@github.com:<your-user-or-org>/${REPO_NAME}.git"
    echo "  git push -u origin main"
  fi
fi

echo "Done."
