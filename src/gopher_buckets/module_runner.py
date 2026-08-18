from gopher_buckets.core import preprocess, project
from gopher_buckets.io import read_bucket_size, read_climate, write_gmsl_projections


def gopher_buckets_project(
    climate_data_file: str,
    bucket_data_path: str,
    scenario: str,
    baseyear: int,
    pyear_start: int,
    pyear_end: int,
    pyear_step: int,
    nsamps: int,
    rng_seed: int,
    coef_a: float,
    coef_b: float,
    coef_c: float,
    coef_m: float,
    coef_n: float,
    output_gslr_file: str,
):
    """Orchestration function for the gopher-buckets module."""

    # Read input data -- these functions live in io.py
    climate_data = read_climate(climate_data_file)

    bucket_size = read_bucket_size(bucket_data_path)

    ## The next two functions live in core.py
    # Pass input data to preprocess function
    prepared_data = preprocess(
        climate_data=climate_data,
        bucket_size=bucket_size,
        scenario=scenario,
        pyear_start=pyear_start,
        pyear_end=pyear_end,
        pyear_step=pyear_step,
        baseyear=baseyear,
    )

    # pass preprocess data to project fn
    projection_ds = project(
        preprocess_data=prepared_data,
        nsamps=nsamps,
        rng_seed=rng_seed,
        coef_a=coef_a,
        coef_b=coef_b,
        coef_c=coef_c,
        coef_m=coef_m,
        coef_n=coef_n,
    )
    # write projection ds to xr.Dataset
    write_gmsl_projections(
        projections=projection_ds,
        output_file=output_gslr_file,
    )
