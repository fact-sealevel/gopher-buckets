from datetime import UTC, datetime
from importlib.metadata import version

import numpy as np
import xarray as xr

CF_CONVENTIONS = "CF-1.11"

# Name of the sea-level variable in GMSL output files
GMSL_VARIABLE = "sea_level_change"

# Allowed values for a GMSL dataset's budget_term coordinate
BUDGET_TERMS = (
    "icesheets",
    "glaciers",
    "landwaterstorage",
    "sterodynamics",
    "verticallandmotion",
    "thermalexpansion",
)


def make_gmsl_projection_ds(
    global_samps: np.ndarray,
    years: np.ndarray,
    scenario: str,
    baseyear: int,
    budget_term: str,
    source_region: str | list[str],
    module_name: str,
    region_names: list[str] | None = None,
) -> xr.Dataset:
    """
    Build a GMSL dataset with dims (sample, year, budget_term, source_region).

    Parameters
    ----------
    global_samps : array-like
        Global mean sea-level change samples in mm, relative to baseyear. Shaped
        (samples, years) for a single source_region, or (samples, years, regions)
        for a list of source regions.
    years : array-like
        Projection years.
    scenario : str
        Emissions scenario name.
    baseyear : int
        Year the projections are relative to.
    budget_term : str
        Part of the sea-level budget the projections belong to. One of
        BUDGET_TERMS.
    source_region : str or list of str
        Region (or regions) the contribution comes from.
    module_name : str
        Name of the module generating the projections.
    region_names : list of str, optional
        Readable names for each source_region, stored as an attribute.

    Returns
    -------
    xarray.Dataset
        Dataset with variable 'sea_level_change' over
        (sample, year, budget_term, source_region).
    """
    if budget_term not in BUDGET_TERMS:
        raise ValueError(
            f"Invalid budget_term '{budget_term}', expected one of {BUDGET_TERMS}"
        )

    samps = np.asarray(global_samps)
    if isinstance(source_region, str):
        source_region = [source_region]
        samps = samps[:, :, np.newaxis]
    # Add a length-1 budget_term axis: [samples, years, 1, regions]
    samps = samps[:, :, np.newaxis, :]
    nsamps = samps.shape[0]
    created = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

    ds = xr.Dataset(
        {
            GMSL_VARIABLE: (
                ("sample", "year", "budget_term", "source_region"),
                samps,
                {
                    "long_name": f"global mean sea-level change relative to {baseyear}",
                    "units": "mm",
                },
            )
        },
        coords={
            "sample": (
                ("sample",),
                np.arange(nsamps),
                {"long_name": "sample index"},
            ),
            "year": (
                ("year",),
                years,
                {"long_name": "calendar year"},
            ),
            "budget_term": (
                ("budget_term",),
                [budget_term],
                {"long_name": "sea-level budget term"},
            ),
            "source_region": (
                ("source_region",),
                source_region,
                {"long_name": "source region of the sea-level contribution"},
            ),
        },
        attrs={
            "Conventions": CF_CONVENTIONS,
            "title": f"Global mean sea-level contribution from {module_name}",
            "source": f"FACTS2 {module_name} {version(module_name)}",
            "history": f"{created}: created by {module_name}",
            "baseyear": baseyear,
            "scenario": scenario,
        },
    )
    if region_names is not None:
        # Kept as an attribute rather than a coordinate so files from different
        # modules can still be concatenated along source_region.
        ds["source_region"].attrs["region_names"] = ", ".join(
            f"{key}: {name}" for key, name in zip(source_region, region_names)
        )
    return ds
