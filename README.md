# Stock Portfolio Tracker

CodeAlpha Python Programming Internship — Task 2

A console application that computes stock portfolio values using a manually defined dictionary of illustrative stock prices.

## Live demo

Explore the live web version: **https://someshwaran0404-code.github.io/CodeAlpha_StockPortfolioTracker/**

`index.html` is a GitHub Pages–ready interactive dashboard that uses the same five symbols, fixed demo prices, validation rules and CSV format as the Python program.

## Features

- Five stock symbols with fixed demonstration prices in USD.
- User entry of stock symbols and positive whole-number share quantities.
- Repeated entries combine automatically.
- Itemized summary and total portfolio value.
- Optional export to a CSV file that opens in Excel.

**Prices are fixed examples for this programming exercise, not live market data.** The program does not recommend investments or calculate performance.

## Run locally

Install Python 3.8 or newer. In this folder, run:

```bash
python portfolio.py
```

On Windows, you may double-click `run.bat` instead or use `py portfolio.py`.

## Example

| Stock | Shares | Price (USD) | Value (USD) |
|---|---:|---:|---:|
| AAPL | 2 | 180 | 360 |
| TSLA | 3 | 250 | 750 |
| **Total** | | | **1,110** |

Enter DONE to view the summary. Type y when asked to save the CSV.

## Run tests

```bash
python -m unittest -v
```

## Concepts

Dictionaries, arithmetic, loops, conditions, functions, input validation, CSV file handling.

## Project files

- `portfolio.py` — main program.
- `test_portfolio.py` — automated tests.
- `index.html` — live interactive web demo (GitHub Pages).
- `run.bat` — Windows launcher.
- `sample_portfolio_report.csv` — example output.
- `DEMO_GUIDE.md` — suggested recording outline.
