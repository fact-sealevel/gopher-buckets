import numpy as np
import pandas as pd
import xarray as xr

from gopher_buckets.facts_gmsl import make_gmsl_ds

# Gophers move water from land into the ocean, uniformly around the globe.
BUDGET_TERM = "landwaterstorage"
SOURCE_REGION = "global"


def preprocess(
    climate_data: xr.Dataset,
    bucket_size: pd.DataFrame,
    scenario: str,
    pyear_start: int,
    pyear_end: int,
    pyear_step: int,
    baseyear: int,
):
    """Preprocess data to prepare for fitting."""

    targyears = np.arange(pyear_start, pyear_end + 1, pyear_step)

    outyears = np.union1d(targyears, [baseyear])
    bucket_by_year = bucket_size.set_index("year")["bucket_size"]
    bucket_size_da = xr.DataArray(
        bucket_by_year.loc[outyears].values, dims="years", coords={"years": outyears}
    )
    return {
        "temperature": climate_data.sel(years=outyears)["surface_temperature"],
        "bucket_size": bucket_size_da,
        "targyears": targyears,
        "scenario": scenario,
        "baseyear": baseyear,
    }


def project(
    preprocess_data: dict,
    nsamps: int,
    rng_seed: int,
    coef_a: float,
    coef_b: float,
    coef_c: float,
    coef_m: float,
    coef_n: float,
) -> xr.Dataset:
    """Project global mean sea-level rise using gopher-buckets model.

    Parameters
    ----------
    preprocess_data : dict
        Preprocessed data from gopher_buckets_preprocess function.
    nsamps : int
        Number of samples to generate.
    rngseed : int
        Seed for random number generator.
    coef_a : float
        Coefficient for quadratic term in f(T).
    coef_b : float
        Coefficient for linear term in f(T).
    coef_c : float
        Constant term in f(T).
    coef_m : float
        Coefficient for linear term in g(P).
    coef_n : float
        Constant term in g(P).
    output_gslrfile : str | None
        Path to output file for GSLR projections. If None, no file is written.

    Returns
    -------
    xarray.Dataset
        GMSL projections, as built by facts_gmsl.make_gmsl_ds.
    """
    temperature = preprocess_data["temperature"]
    bucket_size = preprocess_data["bucket_size"]
    targyears = preprocess_data["targyears"]
    scenario = preprocess_data["scenario"]
    baseyear = preprocess_data["baseyear"]

    rng = np.random.default_rng(rng_seed)

    temperature_inds = rng.choice(
        temperature.sizes["samples"], size=nsamps, replace=True
    )
    t = temperature.isel(samples=temperature_inds)

    f_t = coef_a * t**2 + coef_b * t + coef_c
    g_p = coef_m * bucket_size + coef_n
    gopher_samps = f_t * g_p

    gopher_samps = gopher_samps - gopher_samps.sel(years=baseyear)
    gopher_samps = gopher_samps.sel(years=targyears)

    # gopher_samps is already in mm, relative to baseyear. Transpose by name to
    # the (sample, year) order make_gmsl_ds expects.
    ds = make_gmsl_ds(
        gopher_samps.transpose("samples", "years").values,
        targyears,
        scenario=scenario,
        baseyear=baseyear,
        budget_term=BUDGET_TERM,
        source_region=SOURCE_REGION,
        module_name="gopher-buckets",
    )
    return ds
