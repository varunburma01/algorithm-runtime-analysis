# Nested-Loop Algorithm Runtime Analysis

AI-assisted reconstruction of C algorithms coursework; original course sources and timings were unavailable. Educational, local CPU-time measurement, not production benchmark.

## Reproduce
`cc -std=c11 -O2 -Wall -Wextra -Werror runtime.c -o runtime` then `./runtime`. Use `python -m unittest -v test_runtime` to rebuild with warnings as errors and verify the CSV output, exactly 100*n² operations, nonnegative timings and the operation-count ratio.

## Results
`benchmark.csv` records a new measured CPU-time run across n=100,200,300,400,500; `current_tests.txt` records the four automated checks. The exact operation count rises from 1,000,000 to 25,000,000 (25× for 5× input dimension), consistent with quadratic complexity. Timings are machine-dependent, single-run and not a proof of complexity. The volatile accumulator avoids straightforward optimization removal.

## Limitations
Portable clock() measures CPU time, not wall time. Results depend on compiler, platform, CPU and optimization; use repeated independent measurements for stronger conclusions. No original coursework timing is claimed.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.
