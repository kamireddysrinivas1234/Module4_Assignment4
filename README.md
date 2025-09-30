# Calculator CLI (Python)

A small, test-driven command-line calculator with REPL, history, and a CalculationFactory.

## Setup (Windows + VS Code)
```pwsh
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Test
```pwsh
python -m pytest
```

## Run
```pwsh
python -m app.calculator.cli
```

## Commands
- `add|+`, `sub|-`, `mul|*`, `div|/`
- `history`, `help`, `exit|quit`

### Note on errors
The CLI returns readable messages like `Error: add requires at least 2 numbers`, not tracebacks.


## CI: 100% Coverage Gate
This repo includes a GitHub Actions workflow at `.github/workflows/python-app.yml` that runs tests and **fails the build if coverage is below 100%**.

Locally, `pytest.ini` also enforces `--cov-fail-under=100`.
