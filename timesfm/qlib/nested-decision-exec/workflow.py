#  Copyright (c) Microsoft Corporation.
#  Licensed under the MIT License.
"""
Historical output from the upstream intraday backtest (December 2021).

'The following are analysis results of benchmark return(1day).'
                       risk
mean               0.000651
std                0.012472
annualized_return  0.154967
information_ratio  0.805422
max_drawdown      -0.160445
'The following are analysis results of the excess return without cost(1day).'
                       risk
mean               0.001258
std                0.007575
annualized_return  0.299303
information_ratio  2.561219
max_drawdown      -0.068386
'The following are analysis results of the excess return with cost(1day).'
                       risk
mean               0.001110
std                0.007575
annualized_return  0.264280
information_ratio  2.261392
max_drawdown      -0.071842
[1706497:MainThread](2021-12-07 14:08:30,263) INFO - qlib.workflow - [record_temp.py:441] - Portfolio analysis record 'port_analysis_30minute.
pkl' has been saved as the artifact of the Experiment 2
'The following are analysis results of benchmark return(30minute).'
                       risk
mean               0.000078
std                0.003646
annualized_return  0.148787
information_ratio  0.935252
max_drawdown      -0.142830
('The following are analysis results of the excess return without '
 'cost(30minute).')
                       risk
mean               0.000174
std                0.003343
annualized_return  0.331867
information_ratio  2.275019
max_drawdown      -0.074752
'The following are analysis results of the excess return with cost(30minute).'
                       risk
mean               0.000155
std                0.003343
annualized_return  0.294536
information_ratio  2.018860
max_drawdown      -0.075579
[1706497:MainThread](2021-12-07 14:08:30,277) INFO - qlib.workflow - [record_temp.py:441] - Portfolio analysis record 'port_analysis_5minute.p
kl' has been saved as the artifact of the Experiment 2
'The following are analysis results of benchmark return(5minute).'
                       risk
mean               0.000015
std                0.001460
annualized_return  0.172170
information_ratio  1.103439
max_drawdown      -0.144807
'The following are analysis results of the excess return without cost(5minute).'
                       risk
mean               0.000028
std                0.001412
annualized_return  0.319771
information_ratio  2.119563
max_drawdown      -0.077426
'The following are analysis results of the excess return with cost(5minute).'
                       risk
mean               0.000025
std                0.001412
annualized_return  0.281536
information_ratio  1.866091
max_drawdown      -0.078194
[1706497:MainThread](2021-12-07 14:08:30,287) INFO - qlib.workflow - [record_temp.py:466] - Indicator analysis record 'indicator_analysis_1day
.pkl' has been saved as the artifact of the Experiment 2
'The following are analysis results of indicators(1day).'
        value
ffr  0.945821
pa   0.000324
pos  0.542882
[1706497:MainThread](2021-12-07 14:08:30,293) INFO - qlib.workflow - [record_temp.py:466] - Indicator analysis record 'indicator_analysis_30mi
nute.pkl' has been saved as the artifact of the Experiment 2
'The following are analysis results of indicators(30minute).'
        value
ffr  0.982910
pa   0.000037
pos  0.500806
[1706497:MainThread](2021-12-07 14:08:30,302) INFO - qlib.workflow - [record_temp.py:466] - Indicator analysis record 'indicator_analysis_5min
ute.pkl' has been saved as the artifact of the Experiment 2
'The following are analysis results of indicators(5minute).'
        value
ffr  0.991017
pa   0.000000
pos  0.000000
[1706497:MainThread](2021-12-07 14:08:30,627) INFO - qlib.timer - [log.py:113] - Time cost: 0.014s | waiting `async_log` Done
"""

from copy import deepcopy
import qlib
import fire
import pandas as pd
from qlib.config import C
from qlib.constant import REG_CN
from qlib.utils import init_instance_by_config, flatten_dict
from qlib.workflow import R
from qlib.workflow.record_temp import SignalRecord, PortAnaRecord
from qlib.backtest import collect_data

from prepare_data import missing_parts, provider_paths


class NestedDecisionExecutionWorkflow:
    market = "csi300"
    benchmark = "SH000300"
    data_handler_config = {
        "start_time": "2008-01-01",
        "end_time": "2021-05-31",
        "fit_start_time": "2008-01-01",
        "fit_end_time": "2014-12-31",
        "instruments": market,
    }

    task = {
        "model": {
            "class": "LGBModel",
            "module_path": "qlib.contrib.model.gbdt",
            "kwargs": {
                "loss": "mse",
                "colsample_bytree": 0.8879,
                "learning_rate": 0.0421,
                "subsample": 0.8789,
                "lambda_l1": 205.6999,
                "lambda_l2": 580.9768,
                "max_depth": 8,
                "num_leaves": 210,
                "num_threads": 20,
            },
        },
        "dataset": {
            "class": "DatasetH",
            "module_path": "qlib.data.dataset",
            "kwargs": {
                "handler": {
                    "class": "Alpha158",
                    "module_path": "qlib.contrib.data.handler",
                    "kwargs": data_handler_config,
                },
                "segments": {
                    "train": ("2007-01-01", "2014-12-31"),
                    "valid": ("2015-01-01", "2016-12-31"),
                    "test": ("2020-01-01", "2021-05-31"),
                },
            },
        },
    }

    exp_name = "nested"

    port_analysis_config = {
        "executor": {
            "class": "NestedExecutor",
            "module_path": "qlib.backtest.executor",
            "kwargs": {
                "time_per_step": "day",
                "inner_executor": {
                    "class": "NestedExecutor",
                    "module_path": "qlib.backtest.executor",
                    "kwargs": {
                        "time_per_step": "30min",
                        "inner_executor": {
                            "class": "SimulatorExecutor",
                            "module_path": "qlib.backtest.executor",
                            "kwargs": {
                                "time_per_step": "5min",
                                "generate_portfolio_metrics": True,
                                "verbose": True,
                                "indicator_config": {
                                    "show_indicator": True,
                                },
                            },
                        },
                        "inner_strategy": {
                            "class": "TWAPStrategy",
                            "module_path": "qlib.contrib.strategy.rule_strategy",
                        },
                        "generate_portfolio_metrics": True,
                        "indicator_config": {
                            "show_indicator": True,
                        },
                    },
                },
                "inner_strategy": {
                    "class": "SBBStrategyEMA",
                    "module_path": "qlib.contrib.strategy.rule_strategy",
                    "kwargs": {
                        "instruments": market,
                        "freq": "1min",
                    },
                },
                "track_data": True,
                "generate_portfolio_metrics": True,
                "indicator_config": {
                    "show_indicator": True,
                },
            },
        },
        "backtest": {
            "start_time": "2020-09-20",
            "end_time": "2021-05-20",
            "account": 100000000,
            "exchange_kwargs": {
                "freq": "1min",
                "limit_threshold": 0.095,
                "deal_price": "close",
                "open_cost": 0.0005,
                "close_cost": 0.0015,
                "min_cost": 5,
            },
        },
    }

    def _init_qlib(self, minute=False):
        paths = provider_paths(minute)
        for freq, path in paths.items():
            missing = missing_parts(path, freq)
            if missing:
                setup = "./setup.sh --minute" if minute else "./setup.sh"
                raise SystemExit(f"Missing {freq} data in {path} ({', '.join(missing)}). Run {setup}.")
            end_time = (
                self.data_handler_config["end_time"]
                if freq == "day"
                else self.port_analysis_config["backtest"]["end_time"]
            )
            calendar = (path / "calendars" / f"{freq}.txt").read_text().strip().splitlines()
            if not calendar or pd.Timestamp(calendar[-1]).normalize() < pd.Timestamp(end_time).normalize():
                raise SystemExit(f"The {freq} calendar in {path} must cover {end_time}. Check QLIB_DATA_DIR.")
        qlib.init(provider_uri=paths, region=REG_CN, dataset_cache=None, expression_cache=None)

    def _execution_config(self, mode):
        config = deepcopy(self.port_analysis_config)
        config["backtest"]["benchmark"] = self.benchmark
        if mode == "highfreq":
            return config

        config["backtest"]["exchange_kwargs"]["freq"] = "day"
        config["executor"] = {
            "class": "SimulatorExecutor",
            "module_path": "qlib.backtest.executor",
            "kwargs": {"time_per_step": "day", "generate_portfolio_metrics": True, "verbose": True},
        }
        if mode == "weekly":
            # Qlib executes the entire last weekly step. Load quotes through its Friday.
            end_time = pd.Timestamp(config["backtest"]["end_time"])
            config["backtest"]["end_time"] = pd.offsets.Week(weekday=4).rollforward(end_time)
            config["executor"] = {
                "class": "NestedExecutor",
                "module_path": "qlib.backtest.executor",
                "kwargs": {
                    "time_per_step": "week",
                    "inner_executor": config["executor"],
                    "inner_strategy": {
                        "class": "SBBStrategyEMA",
                        "module_path": "qlib.contrib.strategy.rule_strategy",
                        "kwargs": {"instruments": self.market, "freq": "day"},
                    },
                    "track_data": True,
                    "generate_portfolio_metrics": True,
                },
            }
        return config

    def _run(self, mode, collect=False):
        self._init_qlib(minute=mode == "highfreq")
        model = init_instance_by_config(self.task["model"])
        dataset = init_instance_by_config(self.task["dataset"])
        config = self._execution_config(mode)
        config["strategy"] = {
            "class": "TopkDropoutStrategy",
            "module_path": "qlib.contrib.strategy.signal_strategy",
            "kwargs": {
                "topk": 50,
                "n_drop": 5,
            },
        }
        experiment_name = self.exp_name if mode == "highfreq" else f"{self.exp_name}-{mode}"
        if collect:
            experiment_name += "-collect"
        with R.start(experiment_name=experiment_name):
            R.log_params(**flatten_dict(self.task))
            model.fit(dataset)
            R.save_objects(**{"params.pkl": model})
            recorder = R.get_recorder()
            SignalRecord(model, dataset, recorder).generate()
            predictions = recorder.load_object("pred.pkl")
            config["strategy"]["kwargs"]["signal"] = predictions
            # Keep quotes for every predicted stock, including those that leave the index while held.
            instruments = predictions.index.get_level_values("instrument").unique().tolist()
            config["backtest"]["exchange_kwargs"]["codes"] = instruments
            # Repeated EMA lookups are small and can share caches without spawning a pool per step.
            C["joblib_backend"] = "threading"
            if collect:
                decisions = collect_data(executor=config["executor"], strategy=config["strategy"], **config["backtest"])
                for decision in decisions:
                    print(decision)
            else:
                indicator_method = None if mode == "daily" else "value_weighted"
                PortAnaRecord(recorder, config, indicator_analysis_method=indicator_method).generate()
        print(f"MLflow run ID: {recorder.id}")

    def backtest(self):
        """Run daily portfolio selection with 30-minute and 5-minute execution."""
        self._run("highfreq")

    def backtest_highfreq(self):
        """Run the intraday nested backtest (alias for backtest)."""
        self.backtest()

    def backtest_weekly(self):
        """Run weekly portfolio selection with daily EMA order execution."""
        self._run("weekly")

    def collect_data(self, weekly=False):
        """Print the generated trade decisions. Pass --weekly to use daily data only."""
        self._run("weekly" if weekly else "highfreq", collect=True)

    def check_diff_freq(self, recorder_id=None):
        """Compare daily cumulative costs across two levels of an intraday run."""
        self._init_qlib()
        no_runs = "No completed intraday backtest found. Run ./run.sh backtest_highfreq first."
        try:
            exp = R.get_exp(experiment_name=self.exp_name, create=False)
        except ValueError as error:
            raise SystemExit(no_runs) from error
        if recorder_id is None:
            recorders = exp.list_recorders(rtype="list", filter_string="attributes.status = 'FINISHED'", max_results=1)
            if not recorders:
                raise SystemExit(no_runs)
            recorder = recorders[0]
        else:
            recorder = exp.get_recorder(recorder_id=recorder_id)

        report_dir = PortAnaRecord.artifact_path
        artifacts = recorder.list_artifacts(report_dir)
        daily_report = f"{report_dir}/report_normal_1day.pkl"
        intraday_report = next(
            (path for path in artifacts if path.endswith(("/report_normal_30min.pkl", "/report_normal_30minute.pkl"))),
            None,
        )
        if daily_report not in artifacts or intraday_report is None:
            raise SystemExit(f"Run {recorder.id} is missing its daily or 30-minute report.")
        costs = {
            frequency: recorder.load_object(path)["total_cost"].resample("1D").last()
            for frequency, path in (("30min", intraday_report), ("1day", daily_report))
        }
        aligned = pd.DataFrame(costs).dropna()
        if aligned.empty:
            raise ValueError("The run has no dates with both daily and 30-minute cost reports.")
        pd.testing.assert_series_equal(aligned["30min"], aligned["1day"], check_names=False)
        print(f"Daily and 30-minute cumulative costs match on {len(aligned)} days for {recorder.id}.")

    def backtest_only_daily(self):
        """Run the single-level daily comparison using daily data."""
        self._run("daily")


if __name__ == "__main__":
    fire.Fire(NestedDecisionExecutionWorkflow())
