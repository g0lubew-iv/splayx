# Contributing to splayx

## Development setup

```bash
git clone https://github.com/YOUR_USERNAME/splayx.git
cd splayx

python -m venv .venv
source .venv/bin/activate

pip install -e ".[dev]"
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

## Running tests

```bash
pytest
```

## Code quality

```bash
ruff check .
ruff format --check .
```

## Branching

Use feature branches for new functionality.

Examples:

- `feature/topology-model`
- `feature/simulation-engine`
- `fix/queue-overflow`
- `docs/architecture`

Do not commit directly to `main`.

## Pull requests

Before opening a pull request:

1. Run the test suite.
2. Run Ruff checks.
3. Add tests for new functionality.
4. Update documentation when public behavior changes.

All pull requests must pass CI before merging.
