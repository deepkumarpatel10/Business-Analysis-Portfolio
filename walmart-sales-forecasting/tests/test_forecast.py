"""Offline tests on small deterministic fixtures plus one optional pinned-data check."""
import unittest

import numpy as np
import pandas as pd

from data_source import DEFAULT_CSV, aggregate, check_bytes, load
from forecast import (INITIAL, MODELS, TEST_START, arima110, evaluate, metrics,
                      predict, score, walk)


def stores():
    return pd.DataFrame([
        (d, store, 1.23, 0) for d in ("05-02-2010", "12-02-2010")
        for store in range(1, 46)
    ], columns=["Date", "Store", "Weekly_Sales", "Holiday_Flag"])


def history():
    week = np.arange(143)
    # Exact seasonality with a $520 annual increase, independent of any real CSV.
    y = 10000 + week * 10 + 200 * np.sin(2 * np.pi * week / 52)
    return pd.DataFrame({"sales": y, "holiday": 0},
                        index=pd.date_range("2010-02-05", periods=143, freq="W-FRI"))


class PanelChecks(unittest.TestCase):
    def test_dates_and_money(self):
        weekly = aggregate(stores().sample(frac=1, random_state=8))
        self.assertEqual(weekly.index[0], pd.Timestamp("2010-02-05"))
        self.assertEqual(weekly.sales.tolist(), [55.35, 55.35])

    def test_duplicate_and_missing_store(self):
        df = stores()
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            aggregate(pd.concat([df, df.iloc[:1]]))
        with self.assertRaisesRegex(ValueError, "every store"):
            aggregate(df.iloc[1:])

    def test_missing_week(self):
        df = stores().replace({"12-02-2010": "19-02-2010"})
        with self.assertRaisesRegex(ValueError, "Missing week"):
            aggregate(df)

    def test_conflicting_flag(self):
        df = stores()
        df.loc[0, "Holiday_Flag"] = 1
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            aggregate(df)

    def test_invalid_input(self):
        for bad in (np.nan, np.inf, 1.234):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                df = stores()
                df.loc[0, "Weekly_Sales"] = bad
                aggregate(df)
        with self.assertRaisesRegex(ValueError, "checksum"):
            check_bytes(b"not the pinned file")


class ModelChecks(unittest.TestCase):
    def test_annual_adjustment(self):
        weekly = history()
        p = predict(weekly.sales.iloc[:INITIAL])
        self.assertEqual(set(p), set(MODELS))
        self.assertAlmostEqual(p["seasonal"], weekly.sales.iloc[INITIAL - 52])
        self.assertAlmostEqual(p["adjusted"], weekly.sales.iloc[INITIAL])
        self.assertAlmostEqual(p["adjusted"] - p["seasonal"], 520)

    def test_arima_on_constant_and_linear_history(self):
        self.assertEqual(arima110(np.ones(20)), 1)
        self.assertAlmostEqual(arima110(np.arange(10.0)), 10)

    def test_no_lookahead(self):
        original = history()
        altered = original.copy()
        altered.iloc[TEST_START:, 0] += 100000
        before = walk(original, TEST_START, TEST_START + 1)
        after = walk(altered, TEST_START, TEST_START + 1)
        pd.testing.assert_frame_equal(before[list(MODELS)], after[list(MODELS)])
        self.assertNotEqual(before.actual.iloc[0], after.actual.iloc[0])

    def test_choice_does_not_depend_on_test_values(self):
        sample = history()
        pick, val, test = evaluate(sample)
        sample.iloc[TEST_START:, 0] = 2000
        self.assertEqual(evaluate(sample)[0], pick)
        self.assertEqual((len(val), len(test)), (13, 52))
        self.assertLess(val.index.max(), test.index.min())

    def test_bad_history(self):
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            predict(history().sales[:20])
        with self.assertRaisesRegex(ValueError, "consecutive"):
            predict(history().sales.iloc[::2])

    def test_error_units_and_sign(self):
        m = metrics([100, 200], [90, 220])
        self.assertEqual(m["mae_usd"], 15)
        self.assertAlmostEqual(m["rmse_usd"], np.sqrt(250))
        self.assertAlmostEqual(m["wape_pct"], 10)
        self.assertAlmostEqual(m["mape_pct"], 10)
        self.assertEqual(m["bias_usd"], 5)

    def test_zero_denominators(self):
        self.assertTrue(np.isnan(metrics([0, 10], [1, 9])["mape_pct"]))
        self.assertTrue(np.isnan(metrics([0], [1])["wape_pct"]))
        with self.assertRaises(ValueError):
            metrics([1, 2], [1])

    @unittest.skipUnless(DEFAULT_CSV.exists(), "Run python data_source.py to include the real-data test")
    def test_pinned_results(self):
        weekly = load(DEFAULT_CSV)
        self.assertEqual((len(weekly), weekly.holiday.sum()), (143, 10))
        self.assertEqual(weekly.sales.iloc[0], 49750740.50)
        pick, _, test = evaluate(weekly)
        self.assertEqual(pick, "adjusted")
        self.assertAlmostEqual(score(test).loc[pick, "mae_usd"], 1446914.01, places=2)
        self.assertEqual(score(test).mae_usd.idxmin(), "ridge")
        self.assertEqual(test.holiday.sum(), 4)


if __name__ == "__main__":
    unittest.main()
