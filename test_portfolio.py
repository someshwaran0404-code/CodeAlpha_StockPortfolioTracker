import csv
import tempfile
import unittest
from pathlib import Path
from portfolio import add_holding, portfolio_rows, save_csv, total_value


class PortfolioTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total_value({"AAPL": 2, "TSLA": 3}), 1110)

    def test_duplicate_stock_accumulates(self):
        holdings = {}
        add_holding(holdings, " aapl ", 2)
        add_holding(holdings, "AAPL", 3)
        self.assertEqual(holdings, {"AAPL": 5})

    def test_invalid_entries(self):
        for symbol, qty in [("XYZ", 1), ("AAPL", 0), ("AAPL", -1), ("AAPL", 1.2)]:
            with self.subTest(symbol=symbol, qty=qty):
                with self.assertRaises(ValueError):
                    add_holding({}, symbol, qty)

    def test_report(self):
        with tempfile.TemporaryDirectory() as folder:
            report = save_csv({"AAPL": 2, "TSLA": 3}, Path(folder) / "report.csv")
            with report.open(newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))
            self.assertEqual(rows[-1], ["TOTAL", "", "", "1110"])
            self.assertEqual(len(rows), 4)

    def test_empty(self):
        self.assertEqual(total_value({}), 0)
        self.assertEqual(portfolio_rows({}), [])


if __name__ == "__main__":
    unittest.main()
