#!/usr/bin/env bash
# Deploy the committed code to the VPS and restart the agent, but never while a run is open there.
#   scripts/deploy.sh [practice|graded]
set -euo pipefail
TAG="${1:-practice}"
HOST="deploy@169.58.31.215"
cd "$(dirname "$0")/.."
[ -z "$(git status --porcelain -- desk tests pyproject.toml uv.lock)" ] || { echo "commit first: deploys play a commit"; exit 1; }
COMMIT="$(git rev-parse --short HEAD)"
echo "$COMMIT $(git log -1 --format=%s | cut -c1-80)" > BUILD
tar czf /tmp/credit-desk-deploy.tgz desk tests pyproject.toml uv.lock BUILD README.md
scp -q /tmp/credit-desk-deploy.tgz "$HOST":~/credit-desk-deploy.tgz
ssh "$HOST" "cd ~/credit-desk && tar xzf ~/credit-desk-deploy.tgz && export PATH=\$HOME/.local/bin:\$PATH && uv sync -q --extra trace && uv run pytest -q | tail -1 &&
  if tmux has-session -t desk 2>/dev/null && [ -n \"\$(find var/runs -maxdepth 2 -name events.jsonl -mmin -3 2>/dev/null)\" ]; then
    echo 'a run is playing (ticks in the last 3 minutes): code copied, restart skipped'; exit 0; fi;
  tmux kill-session -t desk 2>/dev/null || true; sleep 1;
  tmux new-session -d -s desk \"export PATH=\\\$HOME/.local/bin:\\\$PATH; while true; do DESK_TAG=$TAG uv run python -m desk.service 2>&1 | tee -a ~/credit-desk/desk.log; sleep 2; done\";
  sleep 8; tmux ls; tail -1 desk.log | grep -o 'tracing: [a-z]*'"
echo "deployed $COMMIT ($TAG)"
