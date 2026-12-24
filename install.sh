#!/usr/bin/env bash
# Install the `explain` command, the small window and its keyboard shortcut for the current user.
# Usage: ./install.sh [--shortcut "<Ctrl><Alt>e"]
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
repo="$PWD"

if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
  echo "explain-it needs Python 3.10 or newer." >&2
  exit 1
fi
if [ ! -x .venv/bin/pip ] && ! python3 -m venv .venv; then
  rm -rf .venv
  echo "Missing a Python package. Run: sudo apt install python3-venv" >&2
  exit 1
fi
.venv/bin/pip install --quiet -r requirements.txt
if ! .venv/bin/playwright install --only-shell chromium; then
  echo "The download failed. Trying the browser already on this computer..."
  .venv/bin/python -c 'from explain_it.check import check_browser; check_browser()' 2>/dev/null || {
    echo "No browser could be used to check the lessons. Try again on another network, or install Google Chrome." >&2
    exit 1
  }
fi

mkdir -p "$HOME/.local/bin"
cat > "$HOME/.local/bin/explain" <<WRAPPER
#!/usr/bin/env bash
# Created by explain-it's install.sh
# A keyboard shortcut starts with a short PATH, so add where AI tools are usually installed
export PATH="\$HOME/.local/bin:\$HOME/.claude/local:$(dirname "$(command -v claude || command -v codex || echo /usr/bin/env)"):\$PATH"
export PYTHONPATH="$repo\${PYTHONPATH:+:\$PYTHONPATH}"
exec "$repo/.venv/bin/python" -m explain_it "\$@"
WRAPPER
chmod +x "$HOME/.local/bin/explain"

.venv/bin/python -m explain_it.desktop --command "$HOME/.local/bin/explain" "$@"
/usr/bin/python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk' 2>/dev/null || command -v zenity >/dev/null ||
  echo "The small window needs: sudo apt install python3-gi gir1.2-gtk-3.0"
command -v claude >/dev/null || command -v codex >/dev/null || echo "No AI tool found: install Claude Code or Codex and sign in."
echo 'Ready. Try: explain "O que é cache?" --size curta'
