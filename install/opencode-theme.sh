#!/bin/bash

# opencode theme matching the Omarchy palette (incl. inside Neovim/sidekick,
# where terminal color queries are answered with fake black/white).
# The theme file is generated from colors.toml, never copied.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../utils/symlink.sh"

mkdir -p "$HOME/.config/opencode/themes"
create_symlink "$SCRIPT_DIR/../files_to_copy/opencode-generate-omarchy-theme.py" "$HOME/.config/opencode/generate-omarchy-theme.py"

CLI_JSON="$HOME/.config/opencode/cli.json"
mkdir -p "$(dirname "$CLI_JSON")"
[ -f "$CLI_JSON" ] || echo '{}' > "$CLI_JSON"
jq '.theme.name = "omarchy"' "$CLI_JSON" > "$CLI_JSON.tmp" && mv "$CLI_JSON.tmp" "$CLI_JSON"

~/.config/opencode/generate-omarchy-theme.py
