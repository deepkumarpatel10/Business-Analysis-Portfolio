# Forecasting weekly sales across 45 Walmart stores

**Retail planning** · Python · pandas · NumPy · scikit-learn · Matplotlib

A planner needs a sales estimate for the coming week. Last year's corresponding week is a useful starting point, especially in December. What if sales have been running higher lately?

Adding the median change from the previous eight weeks reduced **mean absolute error (MAE) by 9.3%** in a historical test. The adjustment beat the seasonal benchmark in 32 of 52 weeks. The result measures forecast error in the sample. An operational pilot would be needed to measure savings or changes in stockouts.

[Analysis notebook](analysis.ipynb) · [Method and data notes](docs/method.md) · [Forecasts by week](results/forecasts.csv) · [Python implementation](forecast.py)

![Weekly sales and forecast errors. The largest shortfall occurred on 6 April 2012.](results/backtest.svg)

## The decision

For an aggregate planning pilot, start with the adjusted seasonal rule. Keep a separate review for event weeks and run ridge regression alongside it. Before using a forecast to order stock, forecast units by item and location, then incorporate lead times, on-hand inventory and service targets.

| Test question | Finding |
| --- | --- |
| How far off was the selected method? | USD 1.447 million per week on average in absolute terms, across all 45 stores combined. |
| Is the error small relative to sales? | Absolute errors totalled 3.01% of observed sales (WAPE). |
| Where was the risk? | MAE reached USD 2.406 million on four holiday-flagged weeks, versus USD 1.367 million on the other 48. Four observations give limited evidence. |
| What would I try next? | Test event-aligned features, store-level errors and the ridge model on a new period that includes another year-end peak. |

## A comparison that respects time

The input has **6,435 store-week records** from 5 February 2010 to 26 October 2012. After validation, sales are summed by Friday into 143 totals. Each forecast uses only completed weeks. The first 78 weeks supply history, the next 13 select the method by lowest MAE, and the last 52 measure performance. Each week an actual becomes available before the next forecast.

| Forecast method | Validation MAE | Test MAE | Test RMSE | Test WAPE |
| --- | ---: | ---: | ---: | ---: |
| Last week | 1.892 | 3.511 | 6.721 | 7.31% |
| Four-week mean | 1.709 | 3.678 | 5.953 | 7.66% |
| ARIMA(1,1,0) | 1.466 | 3.654 | 6.291 | 7.60% |
| Same week last year | 1.189 | 1.596 | 2.130 | 3.32% |
| **Seasonal + median gap** | **0.999** | **1.447** | **1.978** | **3.01%** |
| Seasonal + ridge | 1.527 | 1.353 | 1.943 | 2.82% |

MAE and root mean squared error (RMSE) are in millions of US dollars. See the [detailed comparison](results/metrics.csv) and [holiday breakdown](results/segments.csv).

**Why keep a model that finished second?** The median adjustment won the validation period. Ridge had a lower test MAE, but choosing it after reading the test scores would use the test for selection. The next comparison needs new weeks.

## One forecast, worked through

For 6 April 2012, the previous year's comparison week had USD 45.887 million in sales. Recent annual changes implied a USD 1.922 million increase. The forecast came to USD 47.809 million. Actual sales reached USD 53.502 million, a shortfall of USD 5.693 million. This was the largest miss. Calendar timing and promotion schedules are worth checking before drawing a conclusion about the cause.

## Reproduce the results

Run from this directory with Python 3.12. The first command below creates an optional isolated environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python data_source.py
python forecast.py
python -m unittest discover -s tests -v
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1` for activation. The data script downloads and verifies a pinned [public CSV](https://github.com/Aniketg1998/Walmart-Sales-Analysis/blob/8799c80c8ab8d5e99a19cc843222a06c41233a4c/Walmart%20DataSet.csv). If the download is blocked, save the unmodified raw file as `data/walmart.csv` and rerun the script. The input stays local. The synthetic unit tests run offline, with one additional regression test when the source file is present.

The CLI regenerates the chart and four CSVs under `results/`. [Next week](results/next_week.csv) is a historical illustration for 2 November 2012 outside the available observations. No accuracy claim is attached to it.

## Project background

This is a new portfolio implementation inspired by a 2024 data science internship project. The earlier project referenced [Walmart Sales Forecast on Kaggle](https://www.kaggle.com/datasets/aslanahmedov/walmart-sales-forecast). This edition uses a separately sourced store-week file and a fresh backtest. It describes a public-data exercise with no production deployment or access to private retailer data.
