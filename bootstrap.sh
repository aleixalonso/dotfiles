#!/usr/bin/env bash
set -euo pipefail

DOTFILES_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

install_apps=false
apply_macos=false
for arg in "$@"; do
  case "$arg" in
    --apps) install_apps=true ;;
    --macos) apply_macos=true ;;
    *)
      printf 'Usage: ./bootstrap.sh [--apps] [--macos]\n' >&2
      exit 1
      ;;
  esac
done

echo "Bootstrapping dotfiles from: $DOTFILES_DIR"

if [[ "$install_apps" == true ]]; then
  "$DOTFILES_DIR/install.sh" --apps
else
  "$DOTFILES_DIR/install.sh"
fi

if [[ "$apply_macos" == true ]]; then
  "$DOTFILES_DIR/macos.sh"
fi

echo "Bootstrap complete."
echo "Reload your shell with: source ~/.zshrc"
