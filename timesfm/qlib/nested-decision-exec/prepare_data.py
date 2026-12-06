"""Install the Qlib-format CSI 300 datasets used by workflow.py."""

import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from filelock import FileLock
from qlib.tests.data import GetData


def provider_paths(minute=False):
    root = Path(os.environ.get("QLIB_DATA_DIR", Path(__file__).resolve().parent / ".data"))
    root = root.expanduser().resolve()
    paths = {"day": root / "cn_data"}
    if minute:
        paths["1min"] = root / "cn_data_1min"
    return paths


def missing_parts(path, freq):
    required = (
        f"calendars/{freq}.txt",
        "instruments/all.txt",
        "instruments/csi300.txt",
        f"features/sh000300/close.{freq}.bin",
    )
    return [name for name in required if not (path / name).is_file() or (path / name).stat().st_size == 0]


def install_dataset(path, freq):
    path.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(path.parent / f".{path.name}.lock"):
        missing = missing_parts(path, freq)
        if not missing:
            print(f"Using {freq} data in {path}")
            return
        if path.exists() and (not path.is_dir() or any(path.iterdir())):
            raise SystemExit(
                f"{path} is incomplete (missing {', '.join(missing)}). "
                "Repair it or use QLIB_DATA_DIR to select a different data directory."
            )

        # The archive named 1d_latest ends in September 2020, before this workflow ends.
        archive = "v2/qlib_data_cn_1d_v3.zip" if freq == "day" else "v2/qlib_data_cn_1min_latest.zip"
        with TemporaryDirectory(prefix=f".{path.name}-", dir=path.parent) as staging_dir:
            staged = Path(staging_dir) / "data"
            GetData(delete_zip_file=True).download_data(archive, staged, delete_old=False)
            missing = missing_parts(staged, freq)
            if missing:
                raise SystemExit(f"{archive} is missing {', '.join(missing)}")
            staged.replace(path)
        print(f"Installed {freq} data in {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minute", action="store_true", help="also download the one-minute dataset")
    args = parser.parse_args()
    for frequency, path in provider_paths(args.minute).items():
        install_dataset(path, frequency)
