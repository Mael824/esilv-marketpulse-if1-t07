# MarketPulse - Project scope

## 1. Team

| Member | GitHub | Main responsibilities |
|---|---|---|
| Maël PAGET (team lead) | Mael824 | Scope, Yahoo Finance provider, performance, dashboard controls, README |
| Adja SY | adja07 | Project setup, offline sample, data quality, dashboard, risk indicators |
| Ayse GUNEYSU | ayse3993 | CI, date alignment, market snapshot, release tags, evidence |

- Group and team: IF1 - T07
- Repository: https://github.com/Mael824/esilv-marketpulse-if1-t07
- Scope written on: 28 December 2026
- Instructor validation: obtained

## 2. Financial question

> Over the last year, did JPMorgan Chase and Goldman Sachs perform better or worse than the S&P 500, and which of the two banks had the larger gap?

The two companies are US banks, but their activities are different. JPMorgan Chase has a large retail and commercial bank. Goldman Sachs depends more on investment banking and trading. The comparison shows whether these two profiles moved like the US market.

Target user: a student or a junior analyst who wants a quick and readable comparison.

## 3. Market choice

| Role | Ticker | Name | Listing | Yahoo symbol | Unit |
|---|---|---|---|---|---|
| Instrument A | JPM | JPMorgan Chase & Co. | NYSE | JPM | USD |
| Instrument B | GS | The Goldman Sachs Group, Inc. | NYSE | GS | USD |
| Benchmark | SP500 | S&P 500 | US equity index | ^GSPC | points |

Why this choice:

- both companies belong to the S&P 500, so the benchmark is relevant;
- the three series use the same trading calendar;
- both prices are in US dollars, so there is no currency effect;
- AAPL, used in the labs, is not used here.

## 4. Data

- Source: Yahoo Finance through `yfinance`, a community library and not an official API.
- Bloomberg is not used, because the project must run without a licence.
- Period: one year. Frequency: daily.
- Price used: closing price adjusted for splits, not for dividends (`auto_adjust=False`). The S&P 500 index does not include dividends either, so the three series are comparable. The real return of a shareholder is higher than the displayed one.
- Weekends and holidays: no row exists and none is created.
- Missing values: a row with a missing price is removed. No price is estimated.
- Dates: the comparison only uses the dates available in the three series. Removed dates are shown to the user.
- Offline sample: synthetic prices for the tests and for a demonstration without internet. The application always labels it as a sample.

## 5. Indicators and dashboard

Required indicators:

- period return of each series;
- performance of each bank compared with the S&P 500, in percentage points;
- base 100, cumulative performance and daily returns.

Optional indicators, only once the required part works: volatility, maximum drawdown and correlation.

Dashboard page, from top to bottom:

1. title, source, period, interval and number of common dates;
2. controls: period (1, 3, 6 or 12 months), metric and data source;
3. warnings when data is incomplete, or an error message when it is unavailable;
4. one card per series with its return, its gap with the benchmark and its last price;
5. one chart with the three curves.

## 6. Architecture

```text
src/config.py        the two instruments, the benchmark, the period
src/data/            Yahoo Finance, offline sample, quality checks
src/analytics/       alignment, performance, period, risk
src/app/             snapshot, terminal application, dashboard
tests/               offline tests
scripts/             setup, checks, dashboard launch, version
```

The Yahoo symbols stay in `src/data`. The analytics never know where the prices come from.

## 7. Backlog

Acceptance criteria are written in each Issue.

| Issue | Subject | Developer | Reviewer |
|---|---|---|---|
| [#1](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/1) | Project scope | Maël | Adja |
| [#2](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/2) | Yahoo Finance provider | Maël | Adja |
| [#3](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/3) | Performance calculations | Maël | Adja |
| [#4](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/4) | Dashboard controls | Maël | Adja |
| [#5](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/5) | README and reproduction guide | Maël | Adja |
| [#8](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/8) | Project structure and environment | Adja | Ayse |
| [#9](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/9) | Offline sample | Adja | Ayse |
| [#10](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/10) | Data quality checks | Adja | Ayse |
| [#11](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/11) | Dashboard with three series | Adja | Ayse |
| [#12](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/12) | Risk indicators (optional) | Adja | Ayse |
| [#13](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/13) | Continuous integration | Ayse | Maël |
| [#14](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/14) | Alignment of three series | Ayse | Maël |
| [#15](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/15) | Market snapshot and terminal application | Ayse | Maël |
| [#16](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/16) | Release tags | Ayse | Maël |
| [#17](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/17) | Project evidence | Ayse | Maël |

Milestones: foundations on 28 December, data, analytics and dashboard on 29 December, documentation and delivery on 30 December.

## 8. Run and test

```bash
python -m src.app.dashboard
python -m pytest -q
```

The full procedure is in the README.

## 9. Versions

- Every Pull Request runs Ruff and pytest on Linux.
- After a merge into `main`, a workflow creates a SemVer tag when a `feat` or a `fix` was added. The team chose the automatic tag. Only the tag job can write to the repository, and no tag is created from a Pull Request.
- The delivered version is tagged `v1.0.0` by hand, after the final check.

## 10. Risks and exclusions

| Risk | Answer |
|---|---|
| Yahoo Finance is unavailable or changes its format | Clear error message and offline sample |
| The last day is not finished | The last price can change until the market closes |
| Different dates between series | Common dates only, with a warning |

Not included: Bloomberg, deployment, containers, database, forecasts and investment advice.