# gopher-buckets

Containerized application projecting the global mean sea level (GMSL) contribution of gophers dumping buckets of water into the ocean.

> [!CAUTION]
> This is a toy module, just to be used as an example in an accompanying tutorial. None of it is real :) 

## The model

The physical process under study is gophers dumping buckets of water into the ocean. The magnitude of the sea-level contribution of this process depends on temperature, $T$, and on the size of buckets available to use, $P$:
$$
SL_{gopher}(T,P) = f(T) * g(P)
$$
$$
f(T) = aT^2 + bT + c
$$
$$
g(P) = mP + n
$$

$T$ comes from the climate step of a FACTS experiment; The module pairs a temperature sample with a bucket-size sample `nsamps` times to build an ensemble of GMSL projections, then references each time series to `baseyear`.

## Example

First, create a new directory and prepare input and output data for the run, like

```shell
# Input data we will pass to the container
mkdir -p ./data/input

#manually move input files into ./data/input

# Output projections will appear here
mkdir -p ./data/output
```

Now run the container, for example with Docker, like

```shell
docker run --rm \
    -v ./data/input:/input/:ro \
    -v ./data/output:/output \
    "gopher-buckets" \
    --scenario="ssp126" \
    --climate-data-file="/input/climate.nc" \
    --bucket-size-input-file="/input/bucket_size.csv" \
    --baseyear=2005 \
    --pyear-start=2020 \
    --pyear-end=2150 \
    --pyear-step=10 \
    --nsamps=500 \
    --rng-seed=1234 \
    --coef-a=0.5 \
    --coef-b=0.25 \
    --coef-c=1.01 \
    --coef-m=0.1 \
    --coef-n=0.01 \
    --output-gslr-file="/output/gslr.nc"
```


## Features

Several options and configurations are available when running the container.

```shell
Usage: gopher-buckets [OPTIONS]

Options:
  --climate-data-file TEXT       NetCDF4 file containing climate data (gsat,
                                 ohc, deep ocean temp)  [required]
  --bucket-size-input-file TEXT  Input file containing Gopher statistics
                                 [required]
  --scenario TEXT                Emissions scenario
  --baseyear INTEGER             Base year to which projections are centered
                                 [required]
  --pyear-start INTEGER          Year for which projections start  [required]
  --pyear-end INTEGER            Year for which projections end  [required]
  --pyear-step INTEGER           Step size for projection years  [required]
  --nsamps INTEGER               Number of samples to generate  [required]
  --rng-seed INTEGER             Seed for random number generator
  --coef-a FLOAT                 Coeffecient a
  --coef-b FLOAT                 Coeffecient b
  --coef-c FLOAT                 Coeffecient c
  --coef-m FLOAT                 Coeffecient m
  --coef-n FLOAT                 Coeffecient n
  --output-gslr-file TEXT        Output file for GSLR projections  [required]
  --help                         Show this message and exit.
```

See this help documentation by running:
```shell
uv run gopher-buckets --help
```

## Building the container locally

You can build the container with Docker by cloning the repository locally and then running

```shell
docker build -t gopher-buckets .
```

from the repository root.

