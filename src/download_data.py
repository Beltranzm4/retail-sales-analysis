"""Download the Kaggle retail sales dataset into data/raw/."""
import shutil
from pathlib import Path

import kagglehub

DATASET = "danielsowah123/retail-sales-dataset"
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"


def download_raw_data(force: bool = False) -> list[Path]:
    """Copy the dataset CSVs to data/raw/ and return their paths.

    Files already present are kept unless ``force`` is True.
    """
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    cache_dir = Path(kagglehub.dataset_download(DATASET))

    copied = []
    for src in sorted(cache_dir.glob("*.csv")):
        dst = RAW_DIR / src.name
        if force or not dst.exists():
            shutil.copy2(src, dst)
        copied.append(dst)
    return copied


if __name__ == "__main__":
    for path in download_raw_data():
        print(path)
