#!/bin/bash

set -e

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="$HOME/Library/Application Support/Adobe/CEP/extensions/AI-Caption-Studio"

echo "Installing AI Caption Studio..."

mkdir -p "$TARGET"

cp -R "$PROJECT_DIR/extension/"* "$TARGET/"

echo ""
echo "Installed to:"
echo "$TARGET"
echo ""
echo "Restart After Effects."
