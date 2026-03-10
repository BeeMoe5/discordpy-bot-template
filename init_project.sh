#!/usr/bin/env bash
set -e

echo "Initializing Poetry..."

if ! command -v poetry >/dev/null 2>&1; then
  echo "Poetry not found; install Poetry first."
  exit 1
fi

PY_VERSION=$(cat .python-version 2>/dev/null || echo "3.12")

if ! command -v python$PY_VERSION >/dev/null 2>&1; then
  echo "Python $PY_VERSION is not installed. Please install it first."
  exit 1
fi

echo "Using Python $PY_VERSION"

poetry init -n --python "^$PY_VERSION"
echo "Poetry initialized in $(pwd)"

poetry env use python$PY_VERSION
echo "Poetry venv created at $(poetry env info --path)"

echo "Adding dependencies to pyproject.toml..."
poetry add --lock $(<deps.txt)
echo "Dependencies added"

echo "Installing dependencies into the virtual environment..."
poetry install --no-root
echo "Dependencies installed successfully"

echo "Setup complete."