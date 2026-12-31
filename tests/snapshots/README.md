# Snapshot of the original GMSL output

`gslr.nc` is the unmodified output of gopher-buckets before it was switched to
module-template's `facts_gmsl.py`. `tests/test_snapshot.py` checks that the new
code gives exactly the same values. Never regenerate this file from the new
code to make a test pass.

- Git commit: 499f796 (working tree also had an unused, untracked
  `src/gopher_buckets/facts_gmsl.py` and a blank line in `CHANGELOG.md`;
  neither affects the output)
- Environment: the project's `.venv`, matching `uv.lock` (Python 3.13.6,
  numpy 2.5.2, xarray 2026.7.0)
- Run twice; `sea_level_change` was identical between runs, and the files
  differed only in the `history` timestamp.
- Command, from the repository root:

```shell
gopher-buckets \
    --scenario=ssp126 \
    --climate-data-file=data/input/climate.nc \
    --bucket-size-input-file=data/input/bucket_size.csv \
    --baseyear=2005 \
    --pyear-start=2020 \
    --pyear-end=2150 \
    --pyear-step=10 \
    --nsamps=10 \
    --rng-seed=1234 \
    --coef-a=0.5 \
    --coef-b=0.25 \
    --coef-c=1.01 \
    --coef-m=0.1 \
    --coef-n=0.01 \
    --output-gslr-file=tests/snapshots/gslr.nc
```

Note that `data/input/` is gitignored but its files are committed; the
snapshot test reads them from there.
