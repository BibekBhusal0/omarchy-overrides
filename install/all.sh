#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Fast/simple scripts: run inline, no terminal needed
bash "$SCRIPT_DIR/cursor-theme.sh"
bash "$SCRIPT_DIR/my-bins.sh"
bash "$SCRIPT_DIR/webapp.sh"
bash "$SCRIPT_DIR/opencode-theme.sh"

# Long-running but AUR-free: launch in parallel terminals
omarchy-launch-terminal bash "$SCRIPT_DIR/herdr.sh" &>/dev/null &
omarchy-launch-terminal bash "$SCRIPT_DIR/lofi-music.sh" &>/dev/null &
omarchy-launch-terminal bash "$SCRIPT_DIR/skills.sh" &>/dev/null &
omarchy-launch-terminal bash "$SCRIPT_DIR/t3code.sh" &>/dev/null &
omarchy-launch-terminal bash "$SCRIPT_DIR/lxask.sh" &>/dev/null &
omarchy-launch-terminal bash "$SCRIPT_DIR/osaka-jade.sh" &>/dev/null &

# AUR scripts: must run sequentially to avoid pacman lock conflicts
omarchy-launch-terminal bash -c "
  bash '$SCRIPT_DIR/zsh.sh'
  bash '$SCRIPT_DIR/tmux.sh'
  bash '$SCRIPT_DIR/flyline.sh'
  bash '$SCRIPT_DIR/flea.sh'
  bash '$SCRIPT_DIR/ytm-rs.sh'
  bash '$SCRIPT_DIR/zen-browser.sh'
  bash '$SCRIPT_DIR/others.sh'
  bash '$SCRIPT_DIR/bezel.sh'
" &>/dev/null &
