"""Install the Qlib-format market datasets used by workflow.py."""

import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from filelock import FileLock
from qlib.tests.data import GetData


BENCHMARKS = {"csi300": "SH000300", "nasdaq100": "QQQ"}
DATASETS = {
    "csi300": {"day": ("cn_data", "qlib_data_cn_1d_v3.zip"), "1min": ("cn_data_1min", "qlib_data_cn_1min_latest.zip")},
    "nasdaq100": {"day": ("us_data", "qlib_data_us_1d_latest.zip")},
}


def provider_paths(minute=False, market="csi300"):
    root = Path(os.environ.get("QLIB_DATA_DIR", Path(__file__).resolve().parent / ".data"))
    root = root.expanduser().resolve()
    frequencies = ("day", "1min") if minute else ("day",)
    datasets = DATASETS[market]
    if minute and "1min" not in datasets:
        raise SystemExit(f"The {market} profile supports daily data. Use backtest_weekly or backtest_only_daily.")
    return {freq: root / datasets[freq][0] for freq in frequencies}


def missing_parts(path, freq, market="csi300"):
    benchmark = BENCHMARKS[market].lower()
    required = (
        f"calendars/{freq}.txt",
        "instruments/all.txt",
        f"instruments/{market}.txt",
        f"features/{benchmark}/close.{freq}.bin",
    )
    return [name for name in required if not (path / name).is_file() or (path / name).stat().st_size == 0]


def install_dataset(path, freq, market="csi300"):
    path.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(path.parent / f".{path.name}.lock"):
        missing = missing_parts(path, freq, market)
        if not missing:
            print(f"Using {freq} data in {path}")
            return
        if path.exists() and (not path.is_dir() or any(path.iterdir())):
            raise SystemExit(
                f"{path} is incomplete (missing {', '.join(missing)}). "
                "Repair it or use QLIB_DATA_DIR to select a different data directory."
            )

        # The archive named 1d_latest ends in September 2020, before this workflow ends.
        archive = f"v2/{DATASETS[market][freq][1]}"
        with TemporaryDirectory(prefix=f".{path.name}-", dir=path.parent) as staging_dir:
            staged = Path(staging_dir) / "data"
            GetData(delete_zip_file=True).download_data(archive, staged, delete_old=False)
            missing = missing_parts(staged, freq, market)
            if missing:
                raise SystemExit(f"{archive} is missing {', '.join(missing)}")
            staged.replace(path)
        print(f"Installed {freq} data in {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--market", choices=DATASETS, default="csi300")
    parser.add_argument("--minute", action="store_true", help="also download the one-minute dataset")
    args = parser.parse_args()
    for frequency, path in provider_paths(args.minute, args.market).items():
        install_dataset(path, frequency, args.market)
