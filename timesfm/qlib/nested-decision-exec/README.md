# Nested Decision Execution

This Microsoft Qlib example backtests CSI 300 portfolio selection and order execution at different frequencies. Both modes train a LightGBM model on daily Alpha158 features. The configured backtest runs from September 20, 2020 through May 20, 2021. Weekly execution includes the final trading week through May 21.

## Setup

Install uv. On macOS, install LightGBM's OpenMP runtime with `brew install libomp`. The setup script creates a Python 3.12 virtual environment in `.venv` and installs the pinned Qlib dependencies. [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/)

Run commands from this folder. For the weekly or daily-only backtest, install the daily dataset first.

```bash
./setup.sh
```

To run the intraday backtest, install both daily and one-minute data. The downloads total about 1.5 GB and use about 6 GB after extraction.

```bash
./setup.sh --minute
```

Setup stores the datasets in `.data/cn_data` and `.data/cn_data_1min`. It uses the `v3` daily archive because the archive named `1d_latest` ends in September 2020. You can set `QLIB_DATA_DIR` to a directory with the same layout, such as `~/.qlib/qlib_data`. Use `./setup.sh --deps-only` to install only Python dependencies. [Qlib dataset downloads](https://github.com/SunsetWolf/qlib_dataset/releases/tag/v2)

## Weekly Portfolio Generation and Daily Order Execution

`TopkDropoutStrategy` selects a portfolio weekly. `SBBStrategyEMA` schedules the orders for daily execution.

```bash
./run.sh backtest_weekly
./run.sh collect_data --weekly > weekly-decisions.log
```

## Daily Portfolio Generation and Intraday Order Execution

`TopkDropoutStrategy` selects a portfolio daily. `SBBStrategyEMA` schedules orders in 30-minute windows, and `TWAPStrategy` splits them into 5-minute orders using 1-minute quotes. The original `backtest` command is an alias for this mode.

```bash
./run.sh backtest_highfreq
./run.sh collect_data > intraday-decisions.log
./run.sh check_diff_freq
```

Run `./run.sh backtest_only_daily` for the single-level daily comparison. `collect_data` prints simulated trade decisions to standard output. Backtests print an MLflow run ID and save models, predictions, and portfolio reports under `mlruns/<experiment-id>/<run-id>/artifacts/`.

## Nasdaq-100 Weekly Backtest

```bash
./setup.sh --market nasdaq100
./run.sh backtest_weekly --market nasdaq100
```

The Nasdaq-100 profile uses the public US daily archive under `.data/us_data` and benchmarks against QQQ. It trains on 2008–2016, validates on 2017–2019, and backtests from January 6 through November 6, 2020. The simulation starts with $1 million and charges 5 basis points per buy or sell. The risk report uses 252 trading days for annualization. Run `./run.sh backtest_only_daily --market nasdaq100` for the daily comparison.

The public archive has gaps in historical constituent prices and omits VWAP. The profile uses the available Alpha158 features, skips scores without a closing price, and checks historical index membership at each rebalance. Order planning uses the preceding session's quotes. Simulated fills use the execution day's close. [Public Qlib datasets](https://github.com/SunsetWolf/qlib_dataset/releases/tag/v2)
