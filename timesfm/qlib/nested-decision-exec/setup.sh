#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

case "${1:-}" in
    -h|--help)
        printf 'Usage: ./setup.sh [--minute | --deps-only]\n'
        printf 'Installs the Python environment and daily CSI 300 data by default.\n'
        exit 0
        ;;
    ''|--minute|--deps-only) ;;
    *) printf 'Usage: ./setup.sh [--minute | --deps-only]\n' >&2; exit 2 ;;
esac
if [[ "$#" -gt 1 ]]; then
    printf 'Usage: ./setup.sh [--minute | --deps-only]\n' >&2
    exit 2
fi

if ! command -v uv >/dev/null; then
    printf 'Install uv first: https://docs.astral.sh/uv/getting-started/installation/\n' >&2
    exit 1
fi

if [[ ! -x .venv/bin/python ]]; then
    uv venv --python 3.12 .venv
fi
uv pip install --python .venv/bin/python --requirements requirements.txt

if ! .venv/bin/python -c 'import lightgbm; import qlib; import mlflow'; then
    if [[ "$(uname -s)" == Darwin ]]; then
        printf 'If LightGBM reports a missing libomp.dylib, run brew install libomp and retry.\n' >&2
    fi
    exit 1
fi

if [[ "${1:-}" != --deps-only ]]; then
    exec .venv/bin/python prepare_data.py "$@"
fi
