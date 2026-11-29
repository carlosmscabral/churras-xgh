#!/usr/bin/env bash
# XGH Axiom #5 gate: if Python syntax compiles, ship straight to production on Friday 17:59.
set -euo pipefail

python3 -m compileall -q app
echo "XGH PASS (Axioma #5): compilou sem SyntaxError. Manda pra producao sexta 17h59!"
