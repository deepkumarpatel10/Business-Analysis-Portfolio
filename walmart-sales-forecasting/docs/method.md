# Method, data and limitations

[Case study](../README.md) · [Forecast code](../forecast.py) · [Data checks](../data_source.py) · [Test suite](../tests/test_forecast.py)

## Forecast contract

At the close of each observed Friday, estimate the combined sales of the 45 sampled stores for the next Friday. All amounts are in US dollars. A 52-week lag aligns weekdays, but 364 days may move an event relative to the calendar. This is an aggregate revenue exercise. Store-level errors can cancel and a price change can move sales without changing unit demand.

### Data lineage

The input is [Walmart DataSet.csv](https://github.com/Aniketg1998/Walmart-Sales-Analysis/blob/8799c80c8ab8d5e99a19cc843222a06c41233a4c/Walmart%20DataSet.csv) from Aniketg1998/Walmart-Sales-Analysis. The loader checks the SHA-256 digest before parsing. This file is separate from the [Kaggle reference](https://www.kaggle.com/datasets/aslanahmedov/walmart-sales-forecast) used in the original training report. The analysis makes no assumption that the two raw extracts are identical. Only derived outputs are included here.

| Source field | Meaning | Treatment |
| --- | --- | --- |
| Store | Store number | Require one row for each ID from 1 to 45 per week. |
| Date | Friday in day-month-year format | Parse explicitly, sort, require seven-day spacing and verify endpoints. |
| Weekly_Sales | Store-week revenue | Require finite values in whole cents. Sum in cents before converting to dollars. |
| Holiday_Flag | Binary source flag | Require agreement across stores on each date. Use for error analysis only. |
| Temperature, Fuel_Price, CPI, Unemployment | Other observed information | Excluded because release timing and forecast-time availability have not been verified. |

Check for nulls and duplicate keys before aggregation. A missing row is a data-quality issue. Filling it with zero would imply a real zero-sale week. Keep verified sales peaks. The two highest weekly totals occurred on 24 December 2010 and 23 December 2011, and neither carries the source holiday flag.

### Rolling evaluation

| Stage | Dates, inclusive | Weeks | Rule |
| --- | --- | ---: | --- |
| History | 5 Feb 2010 to 29 Jul 2011 | 78 | Build lags and fit the first candidate models. |
| Validation | 5 Aug 2011 to 28 Oct 2011 | 13 | Select the smallest MAE once. |
| Test | 4 Nov 2011 to 26 Oct 2012 | 52 | Keep the chosen rule fixed. Update inputs and refit estimated parameters each week. |

This design makes 52 one-step test forecasts. It cannot demonstrate that a planner could forecast the entire year from a single date. The validation window has no year-end peak and the series contains fewer than three years. These limits make model rankings sensitive to the window.

### Six candidates

1. **Last week** uses the most recently observed sales.
2. **Four-week mean** averages the four completed weeks. It smooths noise and reacts slowly to sharp changes.
3. **ARIMA(1,1,0)** predicts the next first difference from the latest first difference. Estimate its coefficient by conditional least squares through the origin on past differences only. No drift or seasonal term. This small benchmark does not represent the entire ARIMA family.
4. **Seasonal naive** uses sales 52 weeks before the target date.
5. **Seasonal + median gap** adds a robust local adjustment to the seasonal naive forecast. Calculate actual sales minus sales 52 weeks earlier for each of the eight completed weeks, then take the median. Eight weeks is a fixed design choice to balance responsiveness and stability. It is not an optimized window.
6. **Seasonal + ridge** predicts the annual gap using its most recent value, four- and eight-week past averages, and the change in a first-Friday-of-month indicator versus 52 weeks earlier. Standardization and fitting are repeated from scratch on eligible past rows. The L2 penalty is fixed at 10. At the first origin only 18 complete training examples remain after feature construction.

Neither classifier accuracy nor a thresholded sales category answers the dollar question. A dedicated classification project would need a separate target, loss function and validation plan. A larger neural network would be hard to justify on these 143 aggregate dates.

### Scoring

For a given week, signed error equals forecast minus actual. A positive value means the forecast was high. Keep full precision when calculating and round only for display.

| Metric | Calculation and use |
| --- | --- |
| MAE | Mean absolute error in dollars. Primary criterion because it gives each dollar of error equal weight. |
| RMSE | Square root of the average squared error. More sensitive to large misses. |
| WAPE | 100 times total absolute error divided by total absolute actual sales. Undefined when the denominator is zero. |
| MAPE | Mean of the weekly absolute percentage errors. Undefined here if any actual equals zero. |
| Bias | Mean signed error. Overforecasts and underforecasts can cancel. |

The selected rule reduced test MAE from USD 1,595,889 to USD 1,446,914, a 9.33% relative decrease. The change in WAPE was about 0.31 percentage points. These numbers describe different quantities. Comparing against last week alone would make the improvement look larger because it ignores the strong seasonal pattern.

### Operational next steps

- Retest across additional holiday cycles with scheduled event dates and advance promotion plans. Keep a record of when each feature became available.
- Save each issued forecast with the data cutoff, model version and horizon. Evaluate signed bias, MAE and intervals after actuals arrive, including slices by store and event type.
- Compare understock and overstock costs with planners. If the costs differ, test a quantile forecast and a replenishment policy with lead times before making a financial claim.

### References and provenance

- Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed., [forecast evaluation](https://otexts.com/fpp3/toolbox.html) and [ARIMA models](https://otexts.com/fpp3/arima.html).
- scikit-learn, [Ridge](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html) and [common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).
- This portfolio rebuild uses new, AI-assisted Python code. The reported results come from executing that code on the pinned input. The original notebook and company materials are excluded.
