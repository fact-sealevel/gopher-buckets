"""
Check that switching to module-template's facts_gmsl.py didn't change results.

tests/snapshots/gslr.nc was written by the original code (see
tests/snapshots/README.md); module_outputs runs the current code with the same
inputs and seed. The files differ in layout details, attributes, compression and
timestamp, so only the values are compared, matched by label, and they must be
exactly equal. Never regenerate the snapshot from the new code to make this pass.
"""

from pathlib import Path

import numpy as np
import xarray as xr

from gopher_buckets import io
from gopher_buckets.facts_gmsl import GMSL_DIMS, GMSL_VARIABLE

SNAPSHOT_GSLR = Path(__file__).resolve().parent / "snapshots" / "gslr.nc"


def test_gmsl_values_match_snapshot(module_outputs):
    with (
        xr.open_dataset(SNAPSHOT_GSLR) as old_ds,
        io.read_gmsl_projections(module_outputs["gslr"]) as new_ds,
    ):
        old = old_ds[GMSL_VARIABLE].load()
        new = new_ds[GMSL_VARIABLE].load()

    # The snapshot already uses the GMSL dimension names and mm, so no renaming
    # or unit conversion is needed. Check that rather than assume it.
    assert set(old.dims) == set(GMSL_DIMS), old.dims
    assert old.attrs["units"] == "mm"
    assert new.attrs["units"] == "mm"

    # Same samples, years, budget terms and regions, compared as sets of labels.
    for dim in GMSL_DIMS:
        assert sorted(new[dim].values.tolist()) == sorted(old[dim].values.tolist()), dim

    # Put the new values in the snapshot's label order and dimension order, cast
    # them to the snapshot's dtype, and require exact equality.
    new = new.sel({dim: old[dim].values for dim in GMSL_DIMS}).transpose(*old.dims)
    np.testing.assert_array_equal(new.values.astype(old.dtype), old.values)
