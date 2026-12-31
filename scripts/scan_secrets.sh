#!/usr/bin/env bash
# Fail if the staged diff holds anything shaped like a real key or token (values are never printed).
set -u
hits=$(git diff --cached -U0 | grep -E '^\+' | grep -cE 'sk-or-v1-[A-Za-z0-9]{20}|sk-lf-[A-Za-z0-9-]{20}|pk-lf-[A-Za-z0-9-]{20}|"(app_token|operator_token|inbound_secret|webhook_secret)": "[A-Za-z0-9_.=-]{20,}"|whsec_[A-Za-z0-9+/=]{16}')
names=$(git diff --cached --name-only | grep -cE '(^|/)(\.env|session\.json)$')
if [ "$hits" -gt 0 ] || [ "$names" -gt 0 ]; then echo "secret scan: $hits suspicious line(s), $names secret file(s) staged: not committing"; exit 1; fi
echo "secret scan: clean"
