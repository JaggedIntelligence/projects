#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

if [[ ! -x .venv/bin/python ]]; then
    printf 'Run ./setup.sh first (use ./setup.sh --minute for intraday execution).\n' >&2
    exit 1
fi

export QLIB_MLFLOW_URI="${QLIB_MLFLOW_URI:-file:mlruns}"
exec .venv/bin/python workflow.py "$@"
