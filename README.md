# Nested-Loop Algorithm Runtime Analysis

A small C experiment measuring how nested-loop work grows with input size. The program reports both operation counts and local CPU time so the theoretical growth can be compared with the measurements.

## Reproduce
`cc -std=c11 -O2 -Wall -Wextra -Werror runtime.c -o runtime` then `./runtime`. Use `python -m unittest -v test_runtime` to rebuild with warnings as errors and verify the CSV output, exactly 100*n² operations, nonnegative timings and the operation-count ratio.

## Results
`benchmark.csv` records a new measured CPU-time run across n=100,200,300,400,500; `current_tests.txt` records the four automated checks. The exact operation count rises from 1,000,000 to 25,000,000 (25× for 5× input dimension), consistent with quadratic complexity. Timings are machine-dependent, single-run and not a proof of complexity. The volatile accumulator avoids straightforward optimization removal.

## Limitations
Portable clock() measures CPU time, not wall time. Results depend on compiler, platform, CPU and optimization; use repeated independent measurements for stronger conclusions. No original coursework timing is claimed.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.

## Coursework provenance
This is an AI-assisted reconstruction of the coursework concept. Original course source and timing records were unavailable.

### Repeated timing update
Run `python benchmark_repeated.py` for seven process measurements per size and median/min/max CPU time. Six local tests passed. See `benchmark_repeated.json` for measured summaries; timing remains machine-specific.

Personal reproduction and extension tasks: [contribution record](https://github.com/varunburma01/portfolio-project-roadmap/blob/main/CONTRIBUTIONS.md#algorithm-runtime).
