# Engineering and reproduction guide

## Architecture

Input sizes → nested loops → operation counts → timing CSV.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh

python -m unittest -v test_runtime
cc -std=c11 -O2 -Wall -Wextra -Werror runtime.c -o /tmp/runtime
/tmp/runtime
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm portfolio-demo
```

## Release gates

- The workflow runs actual tests and builds the container; check Actions for run status. A checked-in workflow does not establish a passing result.
- Review dependencies and scan for secrets before publishing.
- Keep private until the repository owner approves public visibility.
- This AI-assisted demo is not a production deployment or evidence of independent candidate implementation.
