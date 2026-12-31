"""
Shared helpers: run gopher-buckets through its CLI with the inputs, seed and
settings used to make tests/snapshots/gslr.nc (see tests/snapshots/README.md).
"""

from pathlib import Path

import pytest
from click.testing import CliRunner

from gopher_buckets.cli import main

INPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "input"

# Must stay the same as the command in tests/snapshots/README.md.
SNAPSHOT_ARGS = [
    "--scenario=ssp126",
    f"--climate-data-file={INPUT_DIR / 'climate.nc'}",
    f"--bucket-size-input-file={INPUT_DIR / 'bucket_size.csv'}",
    "--baseyear=2005",
    "--pyear-start=2020",
    "--pyear-end=2150",
    "--pyear-step=10",
    "--nsamps=10",
    "--rng-seed=1234",
    "--coef-a=0.5",
    "--coef-b=0.25",
    "--coef-c=1.01",
    "--coef-m=0.1",
    "--coef-n=0.01",
]


@pytest.fixture
def module_outputs(tmp_path) -> dict[str, Path]:
    """Run the module with the snapshot settings; return its output files by name."""
    out_dir = tmp_path / "output"
    out_dir.mkdir()
    gslr = out_dir / "gslr.nc"
    CliRunner().invoke(
        main, [*SNAPSHOT_ARGS, f"--output-gslr-file={gslr}"], catch_exceptions=False
    )
    written = sorted(out_dir.iterdir())
    # The module writes one file. If it starts writing more, they need checking
    # here and comparing in test_snapshot.py.
    assert written == [gslr], written
    return {"gslr": gslr}
