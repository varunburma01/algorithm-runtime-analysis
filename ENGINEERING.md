# Reproducible timing protocol

## Design

runtime.c runs 100 repetitions of nested n-by-n work with a volatile accumulator. benchmark_repeated.py compiles once, then summarizes three or more independent process measurements using median, min and max CPU time. Operation counts, not timings, establish exact quadratic growth.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh

python -m unittest -v test_runtime
python benchmark_repeated.py
cc -std=c11 -O2 -Wall -Wextra -Werror runtime.c -o /tmp/runtime
/tmp/runtime
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm portfolio-demo
```

## Evidence and boundaries

Six local checks verify output, 25x operation growth, repeat count and timing summary ordering. benchmark_repeated.json contains seven measured samples per size summarized on the current local machine.

## Next validation

Repeat on a documented CPU/compiler and consider a monotonic wall-time clock separately.

See [CI runs](https://github.com/varunburma01/algorithm-runtime-analysis/actions) for commit-specific test and container status.
