# Qlib Nested Decision Execution

## Purpose

The workflow trains a LightGBM model on daily equity features and uses the resulting scores to drive historical portfolio simulations. **Nested execution** lets portfolio selection and order execution run at different frequencies. The Nasdaq-100 profile selects a portfolio weekly, schedules orders daily, and measures performance against QQQ. The CSI 300 profile also supports intraday execution.

## Architecture

```mermaid
flowchart LR
    Setup["setup.sh and prepare_data.py"] --> Data["Qlib calendars, membership and price data"]
    CLI["run.sh and workflow.py"] --> Profile["Market profile and execution mode"]
    Data --> Model["Daily features and LightGBM"]
    Profile --> Model
    Model --> Scores["Dated instrument scores"]
    Profile --> Strategy["TopkDropoutStrategy"]
    Scores --> Strategy
    Data --> Quotes["Planning and execution quotes"]
    Quotes --> Strategy
    Strategy --> Executor["Qlib executors and fill simulation"]
    Quotes --> Executor
    Executor --> Reports["MLflow reports and positions"]
```

| File | Responsibility |
| --- | --- |
| `setup.sh` | Creates a Python 3.12 virtual environment with `uv`, installs dependencies, checks imports, and invokes data preparation. [Source](nested-decision-exec/setup.sh) |
| `prepare_data.py` | Maps markets and frequencies to archives and local directories. Checks the calendar, universe file, and benchmark files. [Source](nested-decision-exec/prepare_data.py) |
| `run.sh` | Resolves the workflow directory, selects the local Python environment, and starts the workflow with a default local MLflow store. [Source](nested-decision-exec/run.sh) |
| `workflow.py` | Builds the market profile, fits the model, configures strategies and executors, and writes run artifacts. [Source](nested-decision-exec/workflow.py) |
| `requirements.txt` | Pins the core runtime, including Qlib 0.9.7, LightGBM 4.6.0, and MLflow 2.22.4. [Source](nested-decision-exec/requirements.txt) |

## Market profiles and execution modes

| Setting | CSI 300 | Nasdaq-100 |
| --- | --- | --- |
| Universe and benchmark | `csi300` and `SH000300` | `nasdaq100` and `QQQ` |
| Qlib region | `REG_CN` | `REG_US` |
| Input frequencies | Daily, plus one-minute quotes for intraday execution | Daily |
| Feature handler | `Alpha158` | `Alpha158WithoutVWAP`, which removes fields that reference VWAP |
| Starting cash | 100 million CNY | 1 million USD |
| Simulated transaction costs | 5 basis points to buy, 15 to sell, with a 5 CNY minimum | 5 basis points per side, with a zero minimum |
| Exchange price-limit configuration | 9.5% | Qlib US default |

`TopkDropoutStrategy` targets 50 holdings with up to five replacements per decision step. All modes use daily model scores. The simulator marks positions and records costs at each configured reporting frequency.

| Mode | Portfolio selection | Order execution | Markets |
| --- | --- | --- | --- |
| `backtest_only_daily` | Daily | A single daily `SimulatorExecutor` | CSI 300, Nasdaq-100 |
| `backtest_weekly` | Weekly | Daily `SBBStrategyEMA` decisions and daily simulated fills | CSI 300, Nasdaq-100 |
| `backtest_highfreq` | Daily | `SBBStrategyEMA` schedules 30-minute orders. `TWAPStrategy` splits them into 5-minute orders against 1-minute quotes. | CSI 300 |

The original `backtest` command aliases `backtest_highfreq`. The weekly mode loads quotes through the Friday of its final weekly step. The Nasdaq-100 weekly executor records daily marks in weeks when the portfolio has no orders, so its daily return series can be checked against the full session calendar.

## Data and model contract

The default data root is `nested-decision-exec/.data`. `QLIB_DATA_DIR` can point to another root with the same directory layout. Each provider has a `calendars/<frequency>.txt` file, instrument files with dated membership spans, and per-symbol Qlib binary features under `features/`. Setup uses a lock and extracts into a temporary directory before promoting the dataset to its final location. It reuses valid datasets and reports missing files when an existing directory is incomplete.

| Provider | Archive | Calendar range checked locally |
| --- | --- | --- |
| `cn_data` | `qlib_data_cn_1d_v3.zip` | 2005-01-04 through 2021-06-11 |
| `cn_data_1min` | `qlib_data_cn_1min_latest.zip` | 2020-09-14 through 2021-06-21 |
| `us_data` | `qlib_data_us_1d_latest.zip` | 1999-12-31 through 2020-11-10 |

The CSI 300 setup selects the `v3` daily archive because its calendar covers the configured 2021 backtest. The US archive provides OHLCV, adjustment factors, dated Nasdaq-100 constituents, and daily QQQ prices. Calendar coverage and instrument-level price coverage are checked separately. [Public Qlib data releases](https://github.com/SunsetWolf/qlib_dataset/releases/tag/v2)

Qlib builds daily features and the forward-return label in `DatasetH`. LightGBM fits on the training segment and uses the validation segment for early stopping. `SignalRecord` generates dated scores for the test segment and records them in the same MLflow run as the fitted model.

| Nasdaq-100 period | Inclusive dates |
| --- | --- |
| Training and feature fit | 2008-01-02 through 2016-12-28 |
| Validation | 2017-01-03 through 2019-12-27 |
| Test predictions | 2020-01-02 through 2020-11-06 |
| Weekly simulation | 2020-01-06 through 2020-11-06 |

The training and validation cutoffs leave room for the forward label to resolve before the next segment. The first week starts after the prediction period opens, giving the first rebalance access to prior-session scores.

## Nasdaq-100 decision and fill timing

1. **Prepare scores.** The workflow drops scores whose signal-day close is missing or nonpositive. It checks that QQQ returns exist for every trading session in the simulation.
2. **Choose eligible stocks.** Qlib requests scores from the previous decision interval. `IndexMembershipSignal` filters those scores using the membership spans effective on the rebalance date. The execution exchange keeps quotes for the full set of scored instruments so the portfolio can value and sell holdings after a constituent exits.
3. **Size and schedule orders.** `PriorCloseQuote` gives both the portfolio selector and the EMA scheduler quotes from the trading session preceding the start of the requested interval. This keeps a later quote in the weekly window from affecting initial order sizing. Daily execution inherits the orders generated at the weekly rebalance.
4. **Simulate fills and mark the portfolio.** The simulator uses the execution day's close, applies costs, and updates cash and positions. Qlib calculates portfolio returns and indicators at daily and weekly frequencies.

The US risk report uses 252 sessions per year with Qlib's arithmetic risk analysis. The cumulative strategy return in the reference run is the change in account value after costs. The cumulative benchmark return compounds daily QQQ returns over the same dates.

## Running and reviewing experiments

Run these commands from `nested-decision-exec`. macOS needs the LightGBM OpenMP runtime, available as `libomp` through Homebrew. [Setup instructions](nested-decision-exec/README.md)

```bash
./setup.sh --market nasdaq100
./run.sh backtest_weekly --market nasdaq100
./run.sh backtest_only_daily --market nasdaq100
```

The Nasdaq-100 weekly experiment is `nested-nasdaq100-weekly`. Each backtest prints a run ID. The default artifact location is `mlruns/<experiment-id>/<run-id>/artifacts/` beneath `nested-decision-exec`. `QLIB_MLFLOW_URI` allows another tracking location.

| Artifact | Use |
| --- | --- |
| `params.pkl` | Fitted LightGBM model |
| `pred.pkl` and `label.pkl` | Test scores and labels |
| `portfolio_analysis/report_normal_*.pkl` | Account, benchmark, return, turnover, and cost series by frequency |
| `portfolio_analysis/positions_normal_*.pkl` | Position snapshots by frequency |
| `portfolio_analysis/indicators_normal_*.pkl` | Execution indicators by frequency |
| `portfolio_analysis/port_analysis_1day.pkl` | Nasdaq-100 daily benchmark and excess-return risk statistics |

## Reference run and validation

The completed Nasdaq-100 weekly run used experiment ID `954856236018114824` and run ID `40b688aa7661405ead5e1116d92d0c28`. It covered 44 weekly steps and 214 daily sessions, from January 6 through November 6, 2020.

| Result | Value |
| --- | ---: |
| Strategy cumulative return after simulated costs | +32.44% |
| QQQ cumulative return | +38.09% |
| Ending account value | $1,324,386.42 |
| Total simulated transaction costs | $3,989.91 |

- Daily reports covered all 214 expected sessions. QQQ returns reconciled to the archive's daily closes, and compounded net strategy returns reconciled to the ending account value.
- All 342 buy fills matched the archived membership on their execution dates. The July 20, 2020 change from CoStar to Moderna matched Nasdaq's announcement. A separate quote check confirmed that the July 20 rebalance used the July 17 close for planning. [Nasdaq announcement](https://ir.nasdaq.com/news-releases/news-release-details/moderna-inc-join-nasdaq-100-index-beginning-july-20-2020)
- The previously verified CSI 300 intraday run reconciled daily and 30-minute cumulative costs on all 148 days shared by the two reports. `./run.sh check_diff_freq` repeats that comparison for a completed intraday run.

## Data limitations and US intraday extension

The public US archive ends in November 2020 and has gaps in older constituent histories. Its daily feature set omits VWAP. The reference simulation had closing prices for every archived constituent-session in the test window. Later evaluations require a refreshed source for historical membership, prices, and corporate actions as well as new model splits.

US intraday execution would require one-minute bars for the historical constituents and QQQ on the same calendar, with consistent adjustment factors. Build the regular session calendar in `America/New_York` and test the 30-minute and 5-minute executors across early closes and daylight-saving changes. Compare fills and costs across report frequencies and keep annualized US risk metrics based on the daily return series. [Nasdaq market hours and early closes](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)
