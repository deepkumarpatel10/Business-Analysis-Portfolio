"""One-week-ahead forecasts of combined sales. No future observations enter a fit."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data_source import DEFAULT_CSV, load

INITIAL = 78
TEST_START = 91
SEASON = 52
WINDOW = 8
ALPHA = 10.0
MODELS = {
    "last": "Last week",
    "mean4": "Four-week mean",
    "arima": "ARIMA(1,1,0)",
    "seasonal": "Same week last year",
    "adjusted": "Seasonal + median gap",
    "ridge": "Seasonal + ridge",
}


def arima110(y: np.ndarray) -> float:
    """ARIMA(1,1,0), no drift. Conditional least squares on first differences."""
    delta = np.diff(y)
    x = delta[:-1]
    norm = x @ x
    phi = float(x @ delta[1:]) / norm if norm > 0 else 0.0
    return float(y[-1] + phi * delta[-1])


def ridge_gap(history: pd.Series) -> float:
    """Estimate the year-over-year change using only information available at origin."""
    future = history.index[-1] + pd.Timedelta(weeks=1)
    s = history.reindex(history.index.append(pd.DatetimeIndex([future])))
    gap = s - s.shift(SEASON)
    past = gap.shift(1)
    # The first Friday can fall on different retail weeks in adjacent years.
    first = pd.Series((s.index.day <= 7).astype(int), index=s.index)
    features = pd.DataFrame({
        "previous_gap": past,
        "mean_gap_4": past.rolling(4).mean(),
        "mean_gap_8": past.rolling(WINDOW).mean(),
        "first_friday_change": first - first.shift(SEASON),
    }).dropna()
    train = features.iloc[:-1]
    model = make_pipeline(StandardScaler(), Ridge(alpha=ALPHA, solver="svd"))
    model.fit(train, gap.loc[train.index])
    return float(model.predict(features.iloc[[-1]])[0])


def predict(history: pd.Series) -> dict[str, float]:
    """A single forecast origin. Only completed weeks can be passed in."""
    if len(history) < SEASON + WINDOW + 2:
        raise ValueError("Insufficient weekly history")
    if not history.index.equals(pd.date_range(history.index[0], periods=len(history), freq="W-FRI")):
        raise ValueError("Expected consecutive sorted Fridays")
    y = history.to_numpy(dtype=float)
    if not np.isfinite(y).all():
        raise ValueError("Missing or invalid sales")
    base = y[-SEASON]
    gaps = y[SEASON:] - y[:-SEASON]
    return {
        "last": y[-1],
        "mean4": y[-4:].mean(),
        "arima": arima110(y),
        "seasonal": base,
        "adjusted": base + np.median(gaps[-WINDOW:]),
        "ridge": base + ridge_gap(history),
    }


def walk(weekly: pd.DataFrame, start: int, stop: int) -> pd.DataFrame:
    """Forecast first, then reveal the week's actual for scoring and the next origin."""
    rows = []
    for t in range(start, stop):
        estimates = predict(weekly.sales.iloc[:t])
        rows.append({"date": weekly.index[t], "actual": weekly.sales.iloc[t],
                     "holiday": weekly.holiday.iloc[t], **estimates})
    return pd.DataFrame(rows).set_index("date")


def metrics(actual, forecast) -> dict[str, float]:
    y, pred = np.asarray(actual, float), np.asarray(forecast, float)
    if y.ndim != 1 or not y.size or y.shape != pred.shape or not np.isfinite([y, pred]).all():
        raise ValueError("Two matching non-empty arrays of finite numbers required")
    err = pred - y  # positive = overforecast
    ae = np.abs(err)
    return {
        "mae_usd": ae.mean(),
        "rmse_usd": np.sqrt(np.mean(err**2)),
        "wape_pct": 100 * ae.sum() / np.abs(y).sum() if np.any(y) else np.nan,
        "mape_pct": 100 * np.mean(ae / np.abs(y)) if np.all(y) else np.nan,
        "bias_usd": err.mean(),
    }


def score(frame: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame({key: metrics(frame.actual, frame[key]) for key in MODELS}).T
    return out.rename_axis("model")


def evaluate(weekly: pd.DataFrame):
    validation = walk(weekly, INITIAL, TEST_START)
    choice = score(validation).mae_usd.idxmin()
    # Selection ends here. Test scores of other models are diagnostic only.
    test = walk(weekly, TEST_START, len(weekly))
    return choice, validation, test


def run(path: Path, out: Path) -> None:
    weekly = load(path)
    winner, val, test = evaluate(weekly)
    next_week = weekly.index[-1] + pd.Timedelta(weeks=1)
    upcoming = predict(weekly.sales)[winner]
    out.mkdir(parents=True, exist_ok=True)
    scores = pd.concat({"validation": score(val), "test": score(test)}, names=["period"])
    predictions = pd.concat({"validation": val, "test": test}, names=["period"])
    by_flag = pd.DataFrame([{"holiday": int(flag), "weeks": len(part),
                             **metrics(part.actual, part[winner])}
                            for flag, part in test.groupby("holiday")])
    scores.to_csv(out / "metrics.csv", float_format="%.6f")
    predictions.to_csv(out / "forecasts.csv", float_format="%.6f")
    by_flag.to_csv(out / "segments.csv", float_format="%.6f", index=False)
    pd.DataFrame([{"date": next_week.date(), "model": winner, "forecast_usd": upcoming,
                   "status": "unscored"}]).to_csv(out / "next_week.csv", index=False,
                                                 float_format="%.2f")
    from visuals import plot
    plot(test, winner, MODELS[winner], out / "backtest.svg")
    print(f"Selected by validation MAE: {MODELS[winner]}")
    print(scores.round(3).to_string())
    print(by_flag.round(3).to_string(index=False))
    print(f"Unscored historical illustration for {next_week.date()}: ${upcoming:,.2f}")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path, default=DEFAULT_CSV)
    cli.add_argument("--out", type=Path, default=Path("results"))
    args = cli.parse_args()
    run(args.data, args.out)
