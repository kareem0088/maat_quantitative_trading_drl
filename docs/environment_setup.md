# Environment Setup

How the Python environment of Maat Quantitative Trading DRL is defined, installed, verified and updated.

## 1. Requirements

* Python **3.11 to 3.13** (`requires-python = ">=3.11,<3.14"`). The environment was verified on 3.11 and 3.13.
* Git.
* Optional: [uv](https://docs.astral.sh/uv/) for the fully locked workflow.

## 2. Installation

### With pip

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install --upgrade pip
pip install -e ".[dev]"
```

`-e` installs the project in editable mode, so changes under `src/` apply without reinstalling. Code imports through the `src` package, for example `from src.volume_profile import profile`.

To reproduce the exact versions of the lock file instead of resolving fresh ones:

```bash
pip install -r requirements-dev.txt   # runtime and development tools
pip install -e . --no-deps
```

Use `requirements.txt` instead of `requirements-dev.txt` for a runtime-only environment (for example in Docker).

### With uv

```bash
uv sync --extra dev
```

This creates `.venv` from `uv.lock` and installs the project in editable mode. Run commands with `uv run pytest` or activate `.venv` as usual.

### Jupyter

Register the environment as a notebook kernel once:

```bash
python -m ipykernel install --user --name maat --display-name "Python (maat)"
```

Code style, pre-commit hooks and notebook conventions are described in [Development Guidelines](development_guidelines.md).

## 3. Verification

```bash
pytest tests/test_environment_setup.py
```

The test checks the Python version, imports every core library and confirms that the `src` package is discoverable. It passes on both supported ends of the version range.

## 4. Dependencies

Runtime dependencies (`[project].dependencies`):

| Group | Packages |
| :--- | :--- |
| Data processing | NumPy, Polars, Pandas, PyArrow |
| Statistical computing | SciPy, Statsmodels, FilterPy |
| Deep learning | PyTorch |
| Reinforcement learning | Gymnasium, Stable-Baselines3, sb3-contrib |
| Experiment tracking | MLflow |
| Configuration | PyYAML (reads `configs/*.yaml`) |

Development dependencies (`[project.optional-dependencies].dev`): Pytest, Ruff, Jupyter, IPykernel, Pre-commit.

Notes:

* **FilterPy** is included because Kalman filtering is part of the initial design. Remove it from `pyproject.toml` if the Kalman module ends up using only Statsmodels or plain NumPy.
* **PyTorch** from PyPI on Linux bundles CUDA libraries and is a large download. For a CPU-only build or a specific CUDA version, follow the selector at https://pytorch.org/get-started/locally/.

## 5. Version Constraints

* Each dependency has a **lower bound** (the oldest version supported) and, where the project has a stable major version, an **upper bound at the next major release**.
* `pyproject.toml` states what the code is allowed to run on. `uv.lock` states what it was tested on: exact versions of all packages, including transitive ones, for every supported Python version and platform.
* `requirements.txt` and `requirements-dev.txt` are pinned exports of `uv.lock` for tools that do not read it. Do not edit them by hand.

## 6. Changing Dependencies

1. Edit `pyproject.toml` (runtime packages in `dependencies`, tooling in the `dev` extra).
2. Update the lock file and the environment:

   ```bash
   uv lock
   uv sync --extra dev
   ```

3. Regenerate the exports:

   ```bash
   uv export --no-hashes --no-dev --no-emit-project -o requirements.txt
   uv export --no-hashes --extra dev --no-emit-project -o requirements-dev.txt
   ```

4. Run `pytest` and commit `pyproject.toml`, `uv.lock` and both requirements files together.

To upgrade everything within the allowed ranges, run `uv lock --upgrade` and repeat steps 2 to 4.
