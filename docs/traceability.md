# Traceability: tasks, files and architecture

Generated from the project board. Task IDs match issue titles (`[P03-01] ...`). A file listed under several tasks is built up across them.

## 1. Phase flow

```mermaid
flowchart LR
  P1["1. System Architecture & Project Setup"]
  P2["2. Historical Market Data Preparation"]
  P3["3. Statistical EDA & Financial Market Research"]
  P4["4. Kalman State Estimation"]
  P5["5. Market Intelligence & Feature Engineering"]
  P6["6. Trading Environment Engineering"]
  P7["7. Deep Reinforcement Learning"]
  P8["8. Risk Management & Execution"]
  P9["9. Validation, Backtesting & Research"]
  P10["10. Deployment, Monitoring & Documentation"]
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
  P7 --> P8
  P8 --> P9
  P9 --> P10
```

## 2. Architecture components to tasks

| Component | Code | Config | Tasks |
|---|---|---|---|
| Data engineering | src/data/ | configs/data.yaml | P02-* |
| Volume Profile | src/volume_profile/ | configs/volume_profile.yaml | P05-14, P05-15 |
| Kalman state estimation | src/features/kalman.py | configs/kalman.yaml | P04-* |
| Market intelligence | src/intelligence/ | configs/features.yaml | P05-07 to P05-09, P04-08 |
| Feature engineering | src/features/ | configs/features.yaml | P05-* |
| Trading environment | src/environment/ | configs/environment.yaml | P06-* |
| DRL agent | src/agents/, src/tracking/ | configs/ppo.yaml | P07-* |
| Risk management | src/risk/ | configs/risk.yaml | P08-* |
| Backtesting and evaluation | src/backtesting/, src/evaluation/ | configs/evaluation.yaml | P09-* |
| Monitoring, API, dashboard, Docker | src/monitoring/, src/api/, dashboard/ | - | P10-* |
| Execution engine and paper trading (Later) | src/execution/ | - | P10-06 (backlog only) |

## 3. Directory tree with the tasks that create each path

```text
data/ (P02-07, P02-14)
  raw/  never modified
  interim/ (P02-07)
  processed/ (P02-14)
  external/
notebooks/
  01_tick_data_eda.ipynb (P03-*)
  02_data_preprocessing.ipynb (P02-03)
  03_kalman_state_estimation.ipynb (P04-03, P04-10)
  04_volume_profile_analysis.ipynb (P05-14)
  05_market_regime_detection.ipynb (P05-07)
  06_feature_engineering.ipynb (P05-11)
  07_trading_environment.ipynb (P06-14)
  08_baseline_strategies.ipynb (P07-02)
  09_ppo_experiments.ipynb (P07-08)
  10_recurrent_ppo_experiments.ipynb (P07-10)
  11_model_evaluation.ipynb (P09-07)
  12_ablation_studies.ipynb (P09-08)
src/
  config.py, logging_config.py (P01-07)
  data/ collectors (P02-02), processing.py (P02-06, P02-08), validation.py (P02-09, P02-10), storage.py (P02-07, P02-11)
  volume_profile/profile.py (P05-14)
  features/ kalman.py (P04-*), technical.py (P05-02, P05-06), volatility.py (P05-03), microstructure.py (P05-04), volume_profile_features.py (P05-15), feature_pipeline.py (P05-05, P05-10, P05-13)
  intelligence/ state_estimator.py (P04-09), uncertainty.py (P04-08), regime_detector.py (P05-07), market_analyzer.py (P05-08, P05-09)
  environment/ observation.py (P06-02), action_space.py (P06-03), trading_env.py (P06-04, P06-05, P06-10, P06-11), portfolio.py (P06-06, P06-09), execution_simulator.py (P06-07, P06-08)
  agents/ base_agent.py (P07-04, P07-12), ppo_agent.py (P07-04, P07-06), recurrent_ppo.py (P07-10), policy.py (P07-03)
  risk/ risk_manager.py (P08-03, P08-05, P08-07, P08-08, P08-09), position_sizing.py (P08-02), drawdown_control.py (P08-04), exposure_control.py (P08-06)
  backtesting/ backtester.py (P09-03), walk_forward.py (P04-11, P09-02), performance.py (P09-04)
  evaluation/ metrics.py (P09-05, P09-06), benchmarks.py (P07-02, P09-07), robustness.py (P09-10 to P09-12), ablation.py (P09-08, P09-09)
  monitoring/ (P10-01)   tracking/ (P07-05)   api/ (P10-03)   execution/ (Later, P10-06)
configs/ data, volume_profile, kalman, features, environment, ppo, risk, evaluation .yaml (see section 2)
models/ checkpoints (P07-06), policies and artifacts (P07-13)
experiments/ (P07-07, P07-08)    tracking/ (MLflow, P07-05)
dashboard/ (P10-02)
tests/ test_data, test_volume_profile, test_kalman, test_features, test_environment, test_risk (same tasks as their modules)
scripts/ collect_data, preprocess_data (P02-13), build_features (P05-13), train_agent (P07-04), run_backtest (P09-03), evaluate_agent (P09-14)
reports/ (EDA P03-*, Kalman P04-10, risk P08-10, final P09-13, P09-14)
docs/ (see section 4)
```

## 4. Task to files

| Task | Title | Status | Files | Depends on |
|---|---|---|---|---|
| P01-01 | Define project scope and system objectives | done | `docs/project_objectives.md`, `docs/project_scope.md` | - |
| P01-02 | Define system architecture and component interactions | done | `docs/architecture.md`, `docs/architecture_diagram.png`, `docs/data_flow_diagram.png` | P01-01 |
| P01-03 | Establish modular project directory structure | done | `docs/directory_structure.md` | P01-02 |
| P01-04 | Initialize Python project and dependency management | review | `pyproject.toml`, `uv.lock`, `requirements.txt`, `requirements-dev.txt`, `docs/environment_setup.md`, `tests/test_environment_setup.py` | P01-03 |
| P01-05 | Configure development environment and code quality tools | review | `.pre-commit-config.yaml`, `docs/development_guidelines.md`, `.gitignore` | P01-04 |
| P01-06 | Configure Git workflow and repository conventions | todo | `docs/git_workflow.md`, `.github/` | P01-05 |
| P01-07 | Configure logging and centralized configuration | todo | `src/config.py`, `src/logging_config.py`, `configs/` | P01-04, P01-05 |
| P01-08 | Create initial technical documentation | todo | `README.md`, `docs/` | P01-02, P01-03, P01-05 |
| P02-01 | Define historical market data requirements | todo | `docs/data_requirements.md` | P01-01, P01-02 |
| P02-02 | Collect and organize historical 1-second candle files | todo | `scripts/collect_data.py`, `src/data/collectors/` | P02-01 |
| P02-03 | Inspect source data formats and structure | todo | `notebooks/02_data_preprocessing.ipynb`, `reports/data_formats.md` | P02-02 |
| P02-04 | Analyze historical data coverage and completeness | todo | `reports/data_coverage.md` | P02-03 |
| P02-05 | Define data reduction and filtering strategy | todo | `docs/filtering_strategy.md` | P02-04 |
| P02-06 | Implement historical data filtering and reduction | todo | `src/data/processing.py`, `tests/test_data.py` | P02-05, P01-07 |
| P02-07 | Convert raw data into optimized Parquet format | todo | `src/data/storage.py`, `data/interim/` | P02-06 |
| P02-08 | Implement timestamp normalization and chronological ordering | todo | `src/data/processing.py` | P02-07 |
| P02-09 | Detect duplicate, missing, and invalid records | todo | `src/data/validation.py`, `tests/test_data.py` | P02-08 |
| P02-10 | Implement historical data validation pipeline | todo | `src/data/validation.py` | P02-09 |
| P02-11 | Optimize Parquet storage and partitioning strategy | todo | `src/data/storage.py`, `configs/data.yaml` | P02-07 |
| P02-12 | Generate historical data quality and processing reports | todo | `reports/data_quality.md` | P02-10 |
| P02-13 | Implement reproducible data preparation scripts | todo | `scripts/collect_data.py`, `scripts/preprocess_data.py` | P02-06, P02-10, P02-11 |
| P02-14 | Finalize and validate processed historical dataset | todo | `data/processed/`, `docs/dataset_card.md` | P02-12, P02-13 |
| P03-01 | Analyze trading activity and volume distribution | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/tick_activity.md` | P02-14 |
| P03-02 | Analyze intrabar price range and spread assumptions | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/spread.md` | P03-01 |
| P03-03 | Analyze price returns and statistical properties | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/returns.md` | P03-01 |
| P03-04 | Investigate volatility clustering and volatility persistence | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/volatility.md` | P03-03 |
| P03-05 | Analyze intraday and session-based market behavior | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/sessions.md` | P03-01 |
| P03-06 | Investigate price jumps and extreme market events | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/jumps.md` | P03-03 |
| P03-07 | Analyze trend persistence and mean-reversion behavior | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/trend_meanrev.md` | P03-03 |
| P03-08 | Investigate market liquidity proxies and trading costs | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/liquidity_costs.md` | P03-02 |
| P03-09 | Perform temporal stability and distribution shift analysis | todo | `notebooks/01_tick_data_eda.ipynb`, `reports/eda/stability.md` | P03-03, P03-04 |
| P03-10 | Document financial market research findings | todo | `docs/market_research_findings.md` | P03-01, P03-02, P03-03, P03-04, P03-05, P03-06, P03-07, P03-08, P03-09 |
| P04-01 | Research Kalman filtering approaches for financial time series | todo | `docs/kalman_research.md` | P03-10 |
| P04-02 | Design price and trend state-space model | todo | `docs/kalman_research.md`, `configs/kalman.yaml` | P04-01 |
| P04-03 | Implement baseline Kalman Filter | todo | `src/features/kalman.py`, `tests/test_kalman.py`, `notebooks/03_kalman_state_estimation.ipynb` | P04-02 |
| P04-04 | Estimate latent price level and trend components | todo | `src/features/kalman.py`, `notebooks/03_kalman_state_estimation.ipynb` | P04-03 |
| P04-05 | Estimate trend velocity and acceleration | todo | `src/features/kalman.py`, `tests/test_kalman.py` | P04-04 |
| P04-06 | Implement adaptive process and measurement noise | todo | `src/features/kalman.py`, `configs/kalman.yaml`, `tests/test_kalman.py` | P04-04, P03-04 |
| P04-07 | Extract Kalman innovation and residual features | todo | `src/features/kalman.py`, `tests/test_kalman.py` | P04-03 |
| P04-08 | Estimate state uncertainty using covariance | todo | `src/features/kalman.py`, `src/intelligence/uncertainty.py`, `tests/test_kalman.py` | P04-03 |
| P04-09 | Develop dynamic upper and lower trading boundaries | todo | `src/features/kalman.py`, `src/intelligence/state_estimator.py`, `configs/kalman.yaml` | P04-08 |
| P04-10 | Evaluate Kalman estimation stability and responsiveness | todo | `notebooks/03_kalman_state_estimation.ipynb`, `reports/kalman_evaluation.md` | P04-06, P04-09 |
| P04-11 | Implement walk-forward Kalman estimation | todo | `src/features/kalman.py`, `src/backtesting/walk_forward.py`, `tests/test_kalman.py` | P04-10 |
| P04-12 | Package Kalman state estimation module | todo | `src/features/kalman.py`, `configs/kalman.yaml`, `docs/kalman_module.md`, `tests/test_kalman.py` | P04-11 |
| P05-01 | Define market feature taxonomy | todo | `docs/feature_catalogue.md`, `configs/features.yaml` | P03-10 |
| P05-02 | Implement price action and momentum features | todo | `src/features/technical.py`, `tests/test_features.py` | P05-01 |
| P05-03 | Implement volatility and range features | todo | `src/features/volatility.py`, `tests/test_features.py` | P05-01 |
| P05-04 | Implement market microstructure features | todo | `src/features/microstructure.py`, `tests/test_features.py` | P05-01, P03-08 |
| P05-05 | Integrate Kalman-derived features | todo | `src/features/feature_pipeline.py`, `src/features/kalman.py`, `tests/test_features.py` | P04-12, P05-01 |
| P05-06 | Implement normalized price deviation features | todo | `src/features/technical.py`, `tests/test_features.py` | P05-05, P05-14 |
| P05-07 | Develop market regime detection models | todo | `src/intelligence/regime_detector.py`, `notebooks/05_market_regime_detection.ipynb`, `tests/test_features.py` | P05-02, P05-03 |
| P05-08 | Classify trending and ranging conditions | todo | `src/intelligence/market_analyzer.py`, `tests/test_features.py` | P05-07 |
| P05-09 | Detect volatility and structural changes | todo | `src/intelligence/market_analyzer.py`, `tests/test_features.py` | P05-03 |
| P05-10 | Implement feature normalization pipeline | todo | `src/features/feature_pipeline.py`, `models/artifacts/`, `tests/test_features.py` | P05-02, P05-03, P05-04 |
| P05-11 | Perform feature correlation and redundancy analysis | todo | `notebooks/06_feature_engineering.ipynb`, `reports/feature_redundancy.md`, `configs/features.yaml` | P05-10 |
| P05-12 | Validate feature availability and prevent data leakage | todo | `tests/test_features.py`, `docs/leakage_audit.md` | P05-11 |
| P05-13 | Build unified market observation pipeline | todo | `src/features/feature_pipeline.py`, `scripts/build_features.py`, `configs/features.yaml` | P05-12 |
| P05-14 | Implement Volume Profile engine (POC, value area, HVN, LVN) | todo | `src/volume_profile/profile.py`, `configs/volume_profile.yaml`, `tests/test_volume_profile.py`, `notebooks/04_volume_profile_analysis.ipynb` | P03-01 |
| P05-15 | Integrate Volume Profile zones with Kalman boundaries | todo | `src/features/volume_profile_features.py`, `src/features/feature_pipeline.py`, `tests/test_features.py` | P05-14, P04-09 |
| P06-01 | Define trading environment specifications | todo | `docs/environment_spec.md`, `configs/environment.yaml` | P05-13 |
| P06-02 | Design observation space and market state representation | todo | `src/environment/observation.py`, `tests/test_environment.py` | P06-01 |
| P06-03 | Design discrete trading action space | todo | `src/environment/action_space.py`, `tests/test_environment.py` | P06-01 |
| P06-04 | Implement trading environment initialization and reset | todo | `src/environment/trading_env.py`, `tests/test_environment.py` | P06-02, P06-03 |
| P06-05 | Implement market state transition logic | todo | `src/environment/trading_env.py`, `tests/test_environment.py` | P06-04 |
| P06-06 | Implement position and portfolio state management | todo | `src/environment/portfolio.py`, `tests/test_environment.py` | P06-03 |
| P06-07 | Implement order execution simulation with assumed spread | todo | `src/environment/execution_simulator.py`, `tests/test_environment.py` | P06-06, P03-02 |
| P06-08 | Model spread, commission and slippage | todo | `src/environment/execution_simulator.py`, `configs/environment.yaml`, `tests/test_environment.py` | P06-07, P03-08 |
| P06-09 | Implement unrealized and realized PnL calculations | todo | `src/environment/portfolio.py`, `tests/test_environment.py` | P06-07 |
| P06-10 | Design initial reward function | todo | `src/environment/trading_env.py`, `configs/environment.yaml`, `tests/test_environment.py` | P06-09 |
| P06-11 | Implement episode termination conditions | todo | `src/environment/trading_env.py`, `tests/test_environment.py` | P06-10 |
| P06-12 | Implement trading environment validation | todo | `tests/test_environment.py` | P06-11 |
| P06-13 | Benchmark environment performance | todo | `scripts/benchmark_env.py`, `reports/env_benchmark.md` | P06-12 |
| P06-14 | Validate Gymnasium environment compatibility | todo | `tests/test_environment.py`, `notebooks/07_trading_environment.ipynb` | P06-12 |
| P07-01 | Define RL problem formulation | todo | `docs/rl_formulation.md` | P06-14 |
| P07-02 | Establish random and rule-based trading baselines | todo | `src/evaluation/benchmarks.py`, `notebooks/08_baseline_strategies.ipynb` | P06-14 |
| P07-03 | Design PPO policy network architecture | todo | `src/agents/policy.py`, `configs/ppo.yaml` | P07-01 |
| P07-04 | Implement PPO training pipeline | todo | `src/agents/ppo_agent.py`, `src/agents/base_agent.py`, `scripts/train_agent.py`, `configs/ppo.yaml` | P07-03 |
| P07-05 | Integrate MLflow experiment tracking | todo | `src/tracking/mlflow_setup.py`, `src/tracking/experiment_logger.py` | P07-04 |
| P07-06 | Implement training callbacks and checkpointing | todo | `src/agents/ppo_agent.py`, `models/checkpoints/` | P07-05 |
| P07-07 | Tune PPO hyperparameters | todo | `experiments/ppo_tuning/`, `configs/ppo.yaml` | P07-06 |
| P07-08 | Investigate reward scaling and reward shaping | todo | `experiments/reward_shaping/`, `notebooks/09_ppo_experiments.ipynb` | P07-06 |
| P07-09 | Evaluate policy convergence and learning stability | todo | `reports/convergence.md` | P07-07 |
| P07-10 | Implement recurrent PPO experiments | todo | `src/agents/recurrent_ppo.py`, `notebooks/10_recurrent_ppo_experiments.ipynb` | P07-07 |
| P07-11 | Compare feedforward and recurrent policies | todo | `reports/policy_comparison.md` | P07-09, P07-10 |
| P07-12 | Implement model inference interface | todo | `src/agents/base_agent.py`, `tests/test_inference.py` | P07-11 |
| P07-13 | Package trained RL agent | todo | `models/policies/`, `models/artifacts/`, `docs/model_card.md` | P07-12 |
| P08-01 | Define portfolio and capital management rules | todo | `docs/risk_rules.md`, `configs/risk.yaml` | P06-01 |
| P08-02 | Implement dynamic position sizing | todo | `src/risk/position_sizing.py`, `tests/test_risk.py` | P08-01 |
| P08-03 | Implement per-trade risk constraints | todo | `src/risk/risk_manager.py`, `tests/test_risk.py` | P08-02 |
| P08-04 | Implement maximum drawdown protection | todo | `src/risk/drawdown_control.py`, `tests/test_risk.py` | P08-01 |
| P08-05 | Implement daily loss limits | todo | `src/risk/risk_manager.py`, `tests/test_risk.py` | P08-01 |
| P08-06 | Implement maximum exposure constraints | todo | `src/risk/exposure_control.py`, `tests/test_risk.py` | P08-01 |
| P08-07 | Implement stop-loss and take-profit management | todo | `src/risk/risk_manager.py`, `tests/test_risk.py` | P08-03 |
| P08-08 | Implement emergency trading halt mechanism | todo | `src/risk/risk_manager.py`, `tests/test_risk.py` | P08-04, P08-05 |
| P08-09 | Integrate independent risk engine with RL agent | todo | `src/risk/risk_manager.py`, `src/environment/trading_env.py`, `tests/test_risk.py` | P08-03, P08-06, P08-07, P08-08, P06-14 |
| P08-10 | Test risk management under extreme scenarios | todo | `tests/test_risk.py`, `reports/risk_stress_tests.md` | P08-09, P03-06 |
| P09-01 | Design chronological train-validation-test splits | todo | `docs/evaluation_protocol.md`, `configs/evaluation.yaml` | P03-09 |
| P09-02 | Implement walk-forward evaluation framework | todo | `src/backtesting/walk_forward.py` | P09-01, P07-13 |
| P09-03 | Implement realistic historical backtesting | todo | `src/backtesting/backtester.py`, `scripts/run_backtest.py` | P08-09, P09-01 |
| P09-04 | Evaluate net returns after transaction costs | todo | `src/backtesting/performance.py` | P09-03 |
| P09-05 | Implement risk-adjusted performance metrics | todo | `src/evaluation/metrics.py`, `tests/test_metrics.py` | P09-03 |
| P09-06 | Evaluate maximum drawdown and recovery | todo | `src/evaluation/metrics.py` | P09-05 |
| P09-07 | Compare RL agent against baseline strategies | todo | `src/evaluation/benchmarks.py`, `notebooks/11_model_evaluation.ipynb` | P09-05, P07-02 |
| P09-08 | Conduct Kalman feature ablation studies | todo | `src/evaluation/ablation.py`, `notebooks/12_ablation_studies.ipynb` | P09-02 |
| P09-09 | Conduct market regime ablation studies | todo | `src/evaluation/ablation.py` | P09-02 |
| P09-10 | Evaluate performance across market regimes | todo | `src/evaluation/robustness.py` | P09-05, P05-07 |
| P09-11 | Conduct transaction cost sensitivity analysis | todo | `src/evaluation/robustness.py` | P09-04 |
| P09-12 | Evaluate policy robustness across random seeds | todo | `src/evaluation/robustness.py` | P09-02 |
| P09-13 | Perform out-of-sample final evaluation | todo | `reports/final_oos_evaluation.md` | P09-12, P09-07 |
| P09-14 | Generate quantitative performance report | todo | `reports/performance_report.md`, `scripts/evaluate_agent.py` | P09-13, P09-08, P09-09, P09-10, P09-11 |
| P10-01 | Build monitoring and logging for training and evaluation | todo | `src/monitoring/trading_logger.py`, `src/monitoring/agent_monitor.py` | P07-05 |
| P10-02 | Build results dashboard | todo | `dashboard/app.py`, `dashboard/pages/`, `dashboard/components/` | P09-03 |
| P10-03 | Build inference API | todo | `src/api/main.py`, `tests/test_api.py` | P07-13 |
| P10-04 | Containerize the project with Docker | todo | `Dockerfile`, `docker-compose.yml`, `.dockerignore` | P10-03 |
| P10-05 | Write user and developer documentation | todo | `docs/user_guide.md`, `docs/traceability.md` | P09-14 |
| P10-06 | Prepare later-scope backlog (paper trading, execution engine) | todo | `docs/later_backlog.md` | P09-14 |

## 5. File to tasks

| File | Tasks |
|---|---|
| `.dockerignore` | P10-04 |
| `.github/` | P01-06 |
| `.gitignore` | P01-05 |
| `.pre-commit-config.yaml` | P01-05 |
| `Dockerfile` | P10-04 |
| `README.md` | P01-08 |
| `configs/` | P01-07 |
| `configs/data.yaml` | P02-11 |
| `configs/environment.yaml` | P06-01, P06-08, P06-10 |
| `configs/evaluation.yaml` | P09-01 |
| `configs/features.yaml` | P05-01, P05-11, P05-13 |
| `configs/kalman.yaml` | P04-02, P04-06, P04-09, P04-12 |
| `configs/ppo.yaml` | P07-03, P07-04, P07-07 |
| `configs/risk.yaml` | P08-01 |
| `configs/volume_profile.yaml` | P05-14 |
| `dashboard/app.py` | P10-02 |
| `dashboard/components/` | P10-02 |
| `dashboard/pages/` | P10-02 |
| `data/interim/` | P02-07 |
| `data/processed/` | P02-14 |
| `docker-compose.yml` | P10-04 |
| `docs/` | P01-08 |
| `docs/architecture.md` | P01-02 |
| `docs/architecture_diagram.png` | P01-02 |
| `docs/data_flow_diagram.png` | P01-02 |
| `docs/data_requirements.md` | P02-01 |
| `docs/dataset_card.md` | P02-14 |
| `docs/development_guidelines.md` | P01-05 |
| `docs/directory_structure.md` | P01-03 |
| `docs/environment_setup.md` | P01-04 |
| `docs/environment_spec.md` | P06-01 |
| `docs/evaluation_protocol.md` | P09-01 |
| `docs/feature_catalogue.md` | P05-01 |
| `docs/filtering_strategy.md` | P02-05 |
| `docs/git_workflow.md` | P01-06 |
| `docs/kalman_module.md` | P04-12 |
| `docs/kalman_research.md` | P04-01, P04-02 |
| `docs/later_backlog.md` | P10-06 |
| `docs/leakage_audit.md` | P05-12 |
| `docs/market_research_findings.md` | P03-10 |
| `docs/model_card.md` | P07-13 |
| `docs/project_objectives.md` | P01-01 |
| `docs/project_scope.md` | P01-01 |
| `docs/risk_rules.md` | P08-01 |
| `docs/rl_formulation.md` | P07-01 |
| `docs/traceability.md` | P10-05 |
| `docs/user_guide.md` | P10-05 |
| `experiments/ppo_tuning/` | P07-07 |
| `experiments/reward_shaping/` | P07-08 |
| `models/artifacts/` | P05-10, P07-13 |
| `models/checkpoints/` | P07-06 |
| `models/policies/` | P07-13 |
| `notebooks/01_tick_data_eda.ipynb` | P03-01, P03-02, P03-03, P03-04, P03-05, P03-06, P03-07, P03-08, P03-09 |
| `notebooks/02_data_preprocessing.ipynb` | P02-03 |
| `notebooks/03_kalman_state_estimation.ipynb` | P04-03, P04-04, P04-10 |
| `notebooks/04_volume_profile_analysis.ipynb` | P05-14 |
| `notebooks/05_market_regime_detection.ipynb` | P05-07 |
| `notebooks/06_feature_engineering.ipynb` | P05-11 |
| `notebooks/07_trading_environment.ipynb` | P06-14 |
| `notebooks/08_baseline_strategies.ipynb` | P07-02 |
| `notebooks/09_ppo_experiments.ipynb` | P07-08 |
| `notebooks/10_recurrent_ppo_experiments.ipynb` | P07-10 |
| `notebooks/11_model_evaluation.ipynb` | P09-07 |
| `notebooks/12_ablation_studies.ipynb` | P09-08 |
| `pyproject.toml` | P01-04 |
| `reports/convergence.md` | P07-09 |
| `reports/data_coverage.md` | P02-04 |
| `reports/data_formats.md` | P02-03 |
| `reports/data_quality.md` | P02-12 |
| `reports/eda/jumps.md` | P03-06 |
| `reports/eda/liquidity_costs.md` | P03-08 |
| `reports/eda/returns.md` | P03-03 |
| `reports/eda/sessions.md` | P03-05 |
| `reports/eda/spread.md` | P03-02 |
| `reports/eda/stability.md` | P03-09 |
| `reports/eda/tick_activity.md` | P03-01 |
| `reports/eda/trend_meanrev.md` | P03-07 |
| `reports/eda/volatility.md` | P03-04 |
| `reports/env_benchmark.md` | P06-13 |
| `reports/feature_redundancy.md` | P05-11 |
| `reports/final_oos_evaluation.md` | P09-13 |
| `reports/kalman_evaluation.md` | P04-10 |
| `reports/performance_report.md` | P09-14 |
| `reports/policy_comparison.md` | P07-11 |
| `reports/risk_stress_tests.md` | P08-10 |
| `requirements-dev.txt` | P01-04 |
| `requirements.txt` | P01-04 |
| `scripts/benchmark_env.py` | P06-13 |
| `scripts/build_features.py` | P05-13 |
| `scripts/collect_data.py` | P02-02, P02-13 |
| `scripts/evaluate_agent.py` | P09-14 |
| `scripts/preprocess_data.py` | P02-13 |
| `scripts/run_backtest.py` | P09-03 |
| `scripts/train_agent.py` | P07-04 |
| `src/agents/base_agent.py` | P07-04, P07-12 |
| `src/agents/policy.py` | P07-03 |
| `src/agents/ppo_agent.py` | P07-04, P07-06 |
| `src/agents/recurrent_ppo.py` | P07-10 |
| `src/api/main.py` | P10-03 |
| `src/backtesting/backtester.py` | P09-03 |
| `src/backtesting/performance.py` | P09-04 |
| `src/backtesting/walk_forward.py` | P04-11, P09-02 |
| `src/config.py` | P01-07 |
| `src/data/collectors/` | P02-02 |
| `src/data/processing.py` | P02-06, P02-08 |
| `src/data/storage.py` | P02-07, P02-11 |
| `src/data/validation.py` | P02-09, P02-10 |
| `src/environment/action_space.py` | P06-03 |
| `src/environment/execution_simulator.py` | P06-07, P06-08 |
| `src/environment/observation.py` | P06-02 |
| `src/environment/portfolio.py` | P06-06, P06-09 |
| `src/environment/trading_env.py` | P06-04, P06-05, P06-10, P06-11, P08-09 |
| `src/evaluation/ablation.py` | P09-08, P09-09 |
| `src/evaluation/benchmarks.py` | P07-02, P09-07 |
| `src/evaluation/metrics.py` | P09-05, P09-06 |
| `src/evaluation/robustness.py` | P09-10, P09-11, P09-12 |
| `src/features/feature_pipeline.py` | P05-05, P05-10, P05-13, P05-15 |
| `src/features/kalman.py` | P04-03, P04-04, P04-05, P04-06, P04-07, P04-08, P04-09, P04-11, P04-12, P05-05 |
| `src/features/microstructure.py` | P05-04 |
| `src/features/technical.py` | P05-02, P05-06 |
| `src/features/volatility.py` | P05-03 |
| `src/features/volume_profile_features.py` | P05-15 |
| `src/intelligence/market_analyzer.py` | P05-08, P05-09 |
| `src/intelligence/regime_detector.py` | P05-07 |
| `src/intelligence/state_estimator.py` | P04-09 |
| `src/intelligence/uncertainty.py` | P04-08 |
| `src/logging_config.py` | P01-07 |
| `src/monitoring/agent_monitor.py` | P10-01 |
| `src/monitoring/trading_logger.py` | P10-01 |
| `src/risk/drawdown_control.py` | P08-04 |
| `src/risk/exposure_control.py` | P08-06 |
| `src/risk/position_sizing.py` | P08-02 |
| `src/risk/risk_manager.py` | P08-03, P08-05, P08-07, P08-08, P08-09 |
| `src/tracking/experiment_logger.py` | P07-05 |
| `src/tracking/mlflow_setup.py` | P07-05 |
| `src/volume_profile/profile.py` | P05-14 |
| `tests/test_api.py` | P10-03 |
| `tests/test_data.py` | P02-06, P02-09 |
| `tests/test_environment.py` | P06-02, P06-03, P06-04, P06-05, P06-06, P06-07, P06-08, P06-09, P06-10, P06-11, P06-12, P06-14 |
| `tests/test_environment_setup.py` | P01-04 |
| `tests/test_features.py` | P05-02, P05-03, P05-04, P05-05, P05-06, P05-07, P05-08, P05-09, P05-10, P05-12, P05-15 |
| `tests/test_inference.py` | P07-12 |
| `tests/test_kalman.py` | P04-03, P04-05, P04-06, P04-07, P04-08, P04-11, P04-12 |
| `tests/test_metrics.py` | P09-05 |
| `tests/test_risk.py` | P08-02, P08-03, P08-04, P08-05, P08-06, P08-07, P08-08, P08-09, P08-10 |
| `tests/test_volume_profile.py` | P05-14 |
| `uv.lock` | P01-04 |
