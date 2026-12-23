# Configuration and Logging

Task: P01-07.

## Configuration files

All settings live in `configs/*.yaml` and are loaded by `src/config.py`:

| File | Purpose |
|---|---|
| `base.yaml` | Global seed and logging settings |
| `data.yaml`, `volume_profile.yaml`, `kalman.yaml`, `features.yaml` | Data, Volume Profile, Kalman and feature settings |
| `environment.yaml`, `ppo.yaml`, `risk.yaml`, `evaluation.yaml` | Environment, training, risk limits and evaluation |

Files that are still empty load as an empty dictionary. Required keys are checked when a file
is loaded (currently `base.yaml` and `risk.yaml`); add more entries to `REQUIRED` in
`src/config.py` as each file gets its settings.

```python
from src.config import load_config, load_all, save_resolved, set_seed
from src.logging_config import setup_logging

cfg = load_all()                      # every file, validated
set_seed(cfg["base"]["seed"])
setup_logging(cfg["base"]["logging"]["level"], cfg["base"]["logging"]["directory"])
save_resolved(cfg, "experiments/run_001/config.yaml")   # store with the results
```

## Overrides

Precedence, lowest to highest: YAML file, environment variables, explicit overrides.

- Environment: `MAAT__<FILE>__<KEY>`, nested keys separated by `__`.
  `MAAT__BASE__LOGGING__LEVEL=DEBUG`, `MAAT__RISK__MAX_DRAWDOWN=0.03`.
- Command line or code: dotted `key=value`, for one file `load_config("risk", ["max_drawdown=0.03"])`,
  for all files `load_all(["risk.max_drawdown=0.03"])`.
- Values are parsed as YAML (`0.03` is a number, `true` a boolean).

Invalid overrides, unknown keys in `load_all`, missing files, malformed YAML and failed
validation raise `ConfigError` with a message that names the file and key.

## Secrets

Credentials never go in YAML or Git. Keep them in environment variables or a local `.env` file
(ignored by Git, see `docs/git_workflow.md`).

## Logging

`setup_logging()` configures one shared format: `UTC timestamp | level | module | message`.
Application logs go to `logs/app.log`; trading and experiment records written with
`logging.getLogger("maat.trading")` go to `logs/trading.log`. Files rotate at 5 MB (3 backups).
`logs/` is ignored by Git. Use `logging.getLogger(__name__)` in modules; per-module levels can be
passed with `module_levels`.

## Reproducibility

`set_seed(seed)` seeds Python, NumPy and PyTorch from `base.seed`. Save the resolved
configuration of every run with `save_resolved` so it can be repeated.
