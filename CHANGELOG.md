# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `facts_gmsl.py`, copied unchanged from module-template (GMSL layout version 1.0). It builds, checks and writes GMSL projections in the FACTS GMSL format.
- Tests: `tests/test_facts_gmsl.py` from module-template, with a test that runs gopher-buckets and checks its GMSL output with `validate_gmsl`, and `tests/test_snapshot.py`, which checks that results are unchanged against `tests/snapshots/gslr.nc`.
- `numpy` as a direct dependency, and `pytest` as a dev dependency.

### Changed
- GMSL output is built with `facts_gmsl.make_gmsl_ds` and written with `facts_gmsl.write_gmsl`, through `io.write_gmsl_projections`. Output files are now checked against the format before they are written, and `sea_level_change` is compressed. Projected values are unchanged.
- GMSL output files gain the `module` and `facts_gmsl_layout_version` global attributes, and no longer have the `Conventions` attribute.

### Removed
- `utils.make_gmsl_projection_ds`, replaced by `facts_gmsl.make_gmsl_ds`.
