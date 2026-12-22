# Development Guidelines

How code is written, checked and committed in Maat Quantitative Trading DRL. Tool settings live in `pyproject.toml` (Ruff) and `.pre-commit-config.yaml` (commit hooks). Installing the environment itself is described in [Environment Setup](environment_setup.md).

## 1. Setup

After installing the project with `pip install -e ".[dev]"` (or `uv sync --extra dev`), activate the environment and run once:

```bash
# run the checks automatically before every commit
pre-commit install

# make the environment available to notebooks
python -m ipykernel install --user --name maat --display-name "Python (maat)"
```

Pick **Python (maat)** as the kernel when opening a notebook.

| Task | Command |
| :--- | :--- |
| Lint | `ruff check .` |
| Lint and apply safe fixes | `ruff check . --fix` |
| Format | `ruff format .` |
| Run every pre-commit hook on all files | `pre-commit run --all-files` |
| Update hook versions | `pre-commit autoupdate` |
| Run the tests | `pytest` |

## 2. Formatting and Linting

* **Ruff formats the code**; do not format by hand. Line length is 100, strings use double quotes, indentation is 4 spaces, line endings are LF.
* **Ruff checks** pycodestyle (`E`, `W`), pyflakes (`F`), import order (`I`), naming (`N`), modern syntax for Python 3.11 (`UP`), likely bugs (`B`), comprehensions (`C4`), simplifications (`SIM`), NumPy and pandas misuse (`NPY`, `PD`), Ruff-specific rules (`RUF`) and docstring format (`D`).
* **Imports** are grouped standard library, third party, then first party (`src`), each group sorted. Ruff does this. Import through the package, as in `from src.volume_profile import profile`.
* **Exceptions**: fix the finding when possible. If a rule truly does not fit, add `# noqa: <RULE>` on that line with a short reason. For a whole file, use `per-file-ignores` in `pyproject.toml` with a comment. Never disable a rule globally to get one commit through.
* Notebooks, `data/`, `models/` and `tracking/` are excluded from Ruff and from the hooks (see section 6).

## 3. Naming Conventions

| Element | Convention | Example |
| :--- | :--- | :--- |
| Package, module | `lowercase_with_underscores`, short and descriptive | `src/features/kalman.py` |
| Function, method, variable, argument | `snake_case`, verb phrase for functions | `compute_value_area`, `tick_df` |
| Class | `CapWords` | `TradingEnv`, `RiskManager` |
| Constant | `UPPER_SNAKE_CASE`; shared ones go in `src/config.py` | `RANDOM_SEED`, `MAX_DRAWDOWN` |
| Non-public name | one leading underscore | `_build_bins` |
| Data column | `snake_case`, same name in Polars, pandas and Parquet | `tick_volume`, `poc_price` |
| Config key | `snake_case`, grouped per file in `configs/` | `daily_loss_limit` |
| Notebook | `NN_short_topic.ipynb` (two-digit order, lowercase) | `04_volume_profile_analysis.ipynb` |
| Test | `tests/test_<module>.py`, functions `test_<behaviour>` | `test_value_area_covers_70_percent` |

* Use the vocabulary of the project: `poc`, `vah`, `val`, `hvn`, `lvn` (Volume Profile), `drawdown`, `equity`, `position`, `reward`, `observation`. Spell out anything else.
* Names say what a value is, not how it is stored: `bid_ask_spread`, not `tmp2`.
* Put units in the name when they are not obvious: `spread_points`, `holding_time_s`, `risk_fraction`.
* Booleans read as statements: `is_trading_halted`, `has_gap`.

## 4. Type Hints

* Annotate every parameter and return value of public functions and methods in `src/`. Annotations on locals are optional.
* Use built-in generics and union syntax: `list[str]`, `dict[str, float]`, `str | None`, not `typing.List` or `typing.Optional`.
* Prefer these types for data: `pl.DataFrame` or `pl.LazyFrame` for tick and bar data (Polars handles millions of rows), `pd.DataFrame` only where a library requires it, `np.ndarray` (with `numpy.typing.NDArray[np.float64]` when the dtype matters) for numeric arrays, `Path` for file paths.
* Observations and actions of the environment are typed with the Gymnasium spaces they belong to; document shapes in the docstring.
* Use `-> None` for functions that return nothing.
* Ruff does not enforce annotations yet. Reviewers check this for new and changed code.

```python
def compute_value_area(profile: pl.DataFrame, coverage: float = 0.70) -> tuple[float, float]: ...
```

## 5. Docstrings

Google style, enforced by Ruff's `D` rules (format only).

* **Module**: a one-line summary ending with a period.
* **Function, method and class**: required for public ones. The first line is a short imperative summary ending with a period. Add `Args:`, `Returns:` and `Raises:` sections when they add information beyond the signature. Types stay in the annotations, not in the docstring.
* **Trading logic**: state the units, the time zone of timestamps (UTC unless said otherwise) and whether a value uses only past data. A feature or signal that could use future data is a look-ahead bug; say how the function avoids it.
* **Comments** explain why, not what. Remove commented-out code instead of keeping it.
* Missing docstrings are not flagged by Ruff yet (`D100` to `D107` are off) because most modules are still empty placeholders. Add them to every function you write or change.

```python
def compute_poc(profile: pl.DataFrame) -> float:
    """Return the price level with the highest traded tick volume.

    Args:
        profile: Volume Profile with the columns ``price`` and ``tick_volume``.

    Returns:
        The Point of Control price, in the instrument's quote units.

    Raises:
        ValueError: If ``profile`` is empty.
    """
```

## 6. Notebooks

* **Kernel**: always run notebooks with **Python (maat)**.
* **Importing project code**: the package is installed in editable mode, so notebooks import from `src` directly, with no `sys.path` changes:

  ```python
  from src.volume_profile import profile
  ```

* **Reusable logic belongs in `src/`**. A notebook explores and presents; once a function is stable, move it to `src/` and import it instead of copying it.
* **Paths, column names, seeds and parameters** come from `src/config.py` and `configs/`. No absolute paths and no hard-coded seeds or thresholds.
* **Data**: read from `data/` through the project's loaders. Never modify `data/raw/`.
* **Before committing**: choose *Restart Kernel and Run All Cells* and make sure it finishes without errors, so the saved outputs match the code. Cells must run in order, top to bottom.
* **Outputs** stay in the committed notebooks because they document findings. Do not commit large outputs (full DataFrame dumps, very large images) and never commit raw tick data.
* **Check a notebook by hand**: Ruff skips notebooks during normal runs, but lints one passed explicitly, for example `ruff check notebooks/04_volume_profile_analysis.ipynb`.
* **Run one from the terminal**: `jupyter nbconvert --to notebook --execute notebooks/NN_name.ipynb --output /tmp/check.ipynb`.
* Automatic checks for notebooks are off for now because all twelve are empty placeholders (not valid JSON). Once they have content, remove `notebooks` from `extend-exclude` in `pyproject.toml` and from `exclude` in `.pre-commit-config.yaml`.

## 7. Pre-commit Hooks

On every commit, the hooks run on the staged files:

| Hook | Purpose |
| :--- | :--- |
| `trailing-whitespace`, `end-of-file-fixer`, `mixed-line-ending` | Keep files clean and LF-terminated |
| `check-yaml`, `check-toml` | Catch broken configuration files (`configs/*.yaml`, `pyproject.toml`) |
| `check-merge-conflict` | Block leftover conflict markers |
| `check-added-large-files` | Block new files over 1 MB, which keeps tick data out of Git |
| `debug-statements` | Block stray `breakpoint()` and `pdb` calls |
| `ruff-check` (with `--fix`) | Lint and apply safe fixes |
| `ruff-format` | Format Python files |

If a hook changes files, the commit stops. Review the changes, stage them with `git add` and commit again. Do not bypass the hooks with `--no-verify`.
