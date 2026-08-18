import click

from gopher_buckets.module_runner import gopher_buckets_project


## flags for all CLI args
@click.command()
@click.option(
    "--climate-data-file",
    envvar="GOPHER_BUCKETS_CLIMATE_DATA_FILE",
    help="NetCDF4 file containing climate data (gsat, ohc, deep ocean temp)",
    type=str,
    required=True,
)
@click.option(
    "--bucket-size-input-file",
    envvar="BUCKET_SIZE_INPUT_FILE",
    help="Input file containing Gopher statistics",
    type=str,
    required=True,
)
@click.option(
    "--scenario",
    envvar="GOPHER_BUCKETS_SCENARIO",
    help="Emissions scenario",
)
@click.option(
    "--baseyear",
    envvar="GOPHER_BUCKETS_BASEYEAR",
    help="Base year to which projections are centered",
    type=int,
    required=True,
)
@click.option(
    "--pyear-start",
    envvar="GOPHER_BUCKETS_PYEAR_START",
    help="Year for which projections start",
    required=True,
    type=int,
)
@click.option(
    "--pyear-end",
    envvar="GOPHER_BUCKETS_PYEAR_END",
    help="Year for which projections end",
    required=True,
    type=int,
)
@click.option(
    "--pyear-step",
    envvar="GOPHER_BUCKETS_PYEAR_STEP",
    help="Step size for projection years",
    required=True,
    type=int,
)
@click.option(
    "--nsamps",
    envvar="GOPHER_BUCKETS_NSAMPS",
    help="Number of samples to generate",
    required=True,
    type=int,
)
@click.option(
    "--rng-seed",
    envvar="GOPHER_BUCKETS_RNG_SEED",
    help="Seed for random number generator",
    type=int,
)
@click.option(
    "--coef-a",
    type=float,
    help="Coeffecient a",
)
@click.option(
    "--coef-b",
    type=float,
    help="Coeffecient b",
)
@click.option(
    "--coef-c",
    type=float,
    help="Coeffecient c",
)
@click.option(
    "--coef-m",
    type=float,
    help="Coeffecient m",
)
@click.option(
    "--coef-n",
    type=float,
    help="Coeffecient n",
)
@click.option(
    "--output-gslr-file",
    envvar="GOPHER_BUCKETS_OUTPUT_GSLR_FILE",
    help="Output file for GSLR projections",
    required=True,
    type=str,
)

# All flags are passed to the main function
def main(
    climate_data_file: str,
    bucket_size_input_file: str,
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
    click.echo("Hello from gopher-buckets module!")

    # Call function from module_runner script.
    gopher_buckets_project(
        climate_data_file=climate_data_file,
        bucket_data_path=bucket_size_input_file,
        scenario=scenario,
        baseyear=baseyear,
        pyear_start=pyear_start,
        pyear_end=pyear_end,
        pyear_step=pyear_step,
        nsamps=nsamps,
        rng_seed=rng_seed,
        coef_a=coef_a,
        coef_b=coef_b,
        coef_c=coef_c,
        coef_m=coef_m,
        coef_n=coef_n,
        output_gslr_file=output_gslr_file,
    )
