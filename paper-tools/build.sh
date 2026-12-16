#!/usr/bin/env bash
# One-command build: BibTeX + inventory + LaTeX + PDF. No paper claim changes.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$HOME/.local/lib/python3.12/site-packages:${PYTHONPATH:-}"
python3 -c "import reportlab" 2>/dev/null || pip3 install --user --break-system-packages -q reportlab pypandoc-binary
make all check
