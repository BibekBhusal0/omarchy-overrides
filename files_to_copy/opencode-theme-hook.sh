#!/bin/bash

# Regenerate opencode's custom theme from the active Omarchy palette.
# opencode's "system" theme cannot see the host terminal palette inside
# Neovim's :terminal, so sidekick would render a different theme.
python3 "$HOME/.config/opencode/generate-omarchy-theme.py"

# Omarchy's own SIGUSR2 runs before theme-set hooks, so ask opencode to
# re-read the freshly written theme. No running instance is not an error.
pkill -SIGUSR2 -x opencode
(( $? <= 1 ))
