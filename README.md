# MarketPulse

[![CI](https://github.com/Mael824/esilv-marketpulse-if1-t07/actions/workflows/release.yml/badge.svg)](https://github.com/Mael824/esilv-marketpulse-if1-t07/actions)

Comparison of JPMorgan Chase (JPM) and Goldman Sachs (GS) with the S&P 500 over one year, with daily prices from Yahoo Finance.

Final project of the ESILV A4 module "Python, Git, Linux", by Maël PAGET, Adja SY and Ayse GUNEYSU.

![MarketPulse dashboard](docs/dashboard.png)

The initial scope is in [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md) and the project evidence in [docs/EVIDENCE.md](docs/EVIDENCE.md).

## Installation

Python 3.12 or later is required.

Linux, macOS or Codespaces:

```bash
git clone https://github.com/Mael824/esilv-marketpulse-if1-t07.git
cd esilv-marketpulse-if1-t07
./scripts/setup.sh
source .venv/bin/activate
```

Windows PowerShell:

```powershell
git clone https://github.com/Mael824/esilv-marketpulse-if1-t07.git
cd esilv-marketpulse-if1-t07
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No account, key or password is needed.

## Run the application

Dashboard, then open http://127.0.0.1:8050:

```bash
python -m src.app.dashboard
```

Terminal summary:

```bash
python -m src.app.main
```

Without internet, add `--source sample` to either command. The sample contains synthetic prices, not market data, and the application says so.

On Linux, `./scripts/run_dashboard.sh` also starts the dashboard.

## Dashboard

- Period: 1, 3, 6 or 12 months, counted from the last available date.
- Metric: base 100, cumulative performance, gap with the S&P 500 or daily returns.
- Source: Yahoo Finance or offline sample.
- A warning appears when dates are missing, and an error message when the data is unavailable.

## Calculations

All calculations use closing prices on the dates common to the three series.

Period return:

$$
R = \left(\frac{P_{last}}{P_{first}} - 1\right) \times 100
$$

Base 100:

$$
B_t = \frac{P_t}{P_{first}} \times 100
$$

Performance compared with the benchmark, in percentage points:

$$
G = R_{instrument} - R_{benchmark}
$$

Annualised volatility, where the standard deviation is that of the daily returns:

$$
V = s_{daily} \times \sqrt{252}
$$

Maximum drawdown:

$$
D = \min_t \left(\frac{P_t}{\max_{s \le t} P_s} - 1\right) \times 100
$$

The correlation is calculated between the daily returns of each bank and those of the S&P 500.

## Data

| Series | Yahoo symbol | Listing | Unit |
|---|---|---|---|
| JPM | JPM | NYSE | USD |
| GS | GS | NYSE | USD |
| SP500 | ^GSPC | Index | points |

`yfinance` is a community library, not an official Yahoo API. Every source returns the same rows (date, ticker, open, high, low, close, volume), so the calculations do not depend on the source.

## Project structure

```text
src/config.py       instruments, benchmark, period
src/data/           Yahoo provider, sample provider, quality checks
src/analytics/      alignment, performance, period, risk
src/app/            snapshot, terminal application, dashboard
data/sample/        offline synthetic prices
tests/              tests without internet
scripts/            setup, checks, launch, sample generation, version
docs/               scope and evidence
```

## Tests and CI

```bash
ruff check .
ruff format --check .
pytest -q
```

On Linux, `./scripts/check.sh` runs the three commands.

GitHub Actions runs the same checks on every Pull Request, without calling Yahoo Finance. After a merge into `main`, a SemVer tag is created: `feat` increases the minor version and `fix` the patch version. Other commit types do not create a tag.

## Results

Daily prices from Yahoo Finance, from 2025-12-30 to 2026-12-29.

| Series | Return | Gap with the S&P 500 | Volatility | Maximum drawdown |
|---|---|---|---|---|
| JPM | -3.78% | -10.99 pts | 22.69% | -20.47% |
| GS | -8.01% | -15.21 pts | 34.01% | -32.84% |
| S&P 500 | +7.21% | - | 15.88% | -11.84% |

Neither bank beat the S&P 500 over this period. JPMorgan Chase finished 10.99 points behind the index and Goldman Sachs 15.21 points behind, so Goldman Sachs had the larger gap. Both banks were also more volatile than the index and had a deeper maximum drawdown. Goldman Sachs was ahead of the index in July before losing its lead, so the result depends on the dates chosen. One year is not enough to conclude about the long term.

## Known limits

- Dividends are not included, so the return of a shareholder is underestimated.
- During a trading day, the last price is not final.
- Yahoo Finance can be slow, limit the number of requests or change its format.
- Volatility and correlation over one month use about 20 returns only, so they are not very stable.
- Past performance does not predict future performance. This is not investment advice.
