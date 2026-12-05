#!/bin/bash

REPO_DIR="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/.." && pwd)"
source "$REPO_DIR/utils/symlink.sh"

create_symlink "$REPO_DIR/files_to_copy/shell.json" "$HOME/.config/omarchy/shell.json"
create_symlink "$REPO_DIR/files_to_copy/shell.toml" "$HOME/.config/omarchy/shell.toml"

omarchy-restart-shell
