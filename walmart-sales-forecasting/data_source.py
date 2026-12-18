"""Fetch and validate the public Walmart store-week sample. No network on import."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd

COMMIT = "8799c80c8ab8d5e99a19cc843222a06c41233a4c"
URL = ("https://raw.githubusercontent.com/Aniketg1998/Walmart-Sales-Analysis/"
       f"{COMMIT}/Walmart%20DataSet.csv")
DIGEST = "0846b6941217dd938ceba6ae04650ccbbd01f4877a5f88bfa4dbecda54806c8f"
DEFAULT_CSV = Path("data/walmart.csv")
COLUMNS = ["Date", "Store", "Weekly_Sales", "Holiday_Flag"]


def check_bytes(raw: bytes) -> None:
    """Require the pinned source, even if it was downloaded manually."""
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("CSV checksum mismatch. Use the unmodified, pinned download.")


def fetch(path: Path = DEFAULT_CSV) -> Path:
    """Download once. Never overwrite an existing or modified input."""
    if path.exists():
        check_bytes(path.read_bytes())
    else:
        with urlopen(URL, timeout=30) as response:
            raw = response.read(1_000_000)
        check_bytes(raw)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as output:
            output.write(raw)
    return path


def aggregate(rows: pd.DataFrame) -> pd.DataFrame:
    """Validate the store panel before adding currency in integer cents."""
    df = rows.loc[:, COLUMNS].copy()
    if df.isna().any().any():
        raise ValueError("Missing date, sales, store or holiday flag")
    df["Date"] = pd.to_datetime(df.Date, format="%d-%m-%Y", errors="raise")
    if not df.Date.dt.dayofweek.eq(4).all():
        raise ValueError("Each weekly observation must be a Friday")
    if df.duplicated(["Date", "Store"]).any():
        raise ValueError("Duplicate store-week")
    df["Weekly_Sales"] = pd.to_numeric(df.Weekly_Sales, errors="raise")
    scaled = df.Weekly_Sales.to_numpy() * 100
    if not np.isfinite(scaled).all() or not np.allclose(scaled, np.rint(scaled), rtol=0, atol=1e-5):
        raise ValueError("Sales must be finite currency amounts in whole cents")
    df["cents"] = np.rint(scaled).astype("int64")
    if not df.Holiday_Flag.isin([0, 1]).all():
        raise ValueError("Expected a binary holiday flag")
    by_week = df.groupby("Date", sort=True)
    if set(df.Store) != set(range(1, 46)) or not by_week.size().eq(45).all():
        raise ValueError("Expected every store from 1 to 45 exactly once per date")
    if not by_week.Holiday_Flag.nunique().eq(1).all():
        raise ValueError("Conflicting holiday flags for the same date")
    weekly = pd.DataFrame({"sales": by_week.cents.sum() / 100,
                           "holiday": by_week.Holiday_Flag.first()})
    expected = pd.date_range(weekly.index.min(), weekly.index.max(), freq="W-FRI")
    if not weekly.index.equals(expected):
        raise ValueError("Missing week. Do not silently substitute zero.")
    return weekly


def load(path: Path) -> pd.DataFrame:
    raw = path.read_bytes()
    check_bytes(raw)
    weekly = aggregate(pd.read_csv(BytesIO(raw), usecols=COLUMNS))
    if not weekly.index.equals(pd.date_range("2010-02-05", "2012-10-26", freq="W-FRI")):
        raise ValueError("Backtest requires the original 143 dates")
    return weekly


if __name__ == "__main__":
    print(f"Verified {fetch()}")
