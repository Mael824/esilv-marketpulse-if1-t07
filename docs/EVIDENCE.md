# Project evidence

- Repository: https://github.com/Mael824/esilv-marketpulse-if1-t07
- Scope: [PROJECT_SCOPE.md](PROJECT_SCOPE.md)
- CI runs: https://github.com/Mael824/esilv-marketpulse-if1-t07/actions
- Versions: https://github.com/Mael824/esilv-marketpulse-if1-t07/tags
- Delivered version: `v1.0.0` (to be created at delivery)

## Contributions

| Member | Issues developed | Pull Requests | Reviews |
|---|---|---|---|
| Maël | [#1](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/1), [#2](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/2), [#3](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/3), [#4](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/4), [#5](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/5) | [authored](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+author%3AMael824) | [reviewed](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+reviewed-by%3AMael824) |
| Adja | [#8](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/8), [#9](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/9), [#10](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/10), [#11](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/11), [#12](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/12) | [authored](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+author%3Aadja07) | [reviewed](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+reviewed-by%3Aadja07) |
| Ayse | [#13](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/13), [#14](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/14), [#15](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/15), [#16](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/16), [#17](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/17) | [authored](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+author%3Aayse3993) | [reviewed](https://github.com/Mael824/esilv-marketpulse-if1-t07/pulls?q=is%3Apr+reviewed-by%3Aayse3993) |

Each Issue shows the Pull Request that closed it once merged.

## Representative work

| Subject | Developer | Issue | Main files |
|---|---|---|---|
| Yahoo Finance rows and errors | Maël | [#2](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/2) | `src/data/yahoo_provider.py` |
| Dashboard with three series | Adja | [#11](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/11) | `src/app/dashboard.py`, `src/app/components.py` |
| Alignment of three series | Ayse | [#14](https://github.com/Mael824/esilv-marketpulse-if1-t07/issues/14) | `src/analytics/alignment.py` |

## Demonstration

```bash
python -m src.app.main
python -m src.app.dashboard
```

1. Show the source, the period and the number of common dates.
2. Read the return of JPM, GS and the S&P 500, then the two gaps.
3. Change the period to 3 months and check that base 100 starts again at 100.
4. Select the offline sample and show the warning about the missing date.
