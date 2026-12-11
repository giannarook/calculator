#!/bin/bash
set -e
rm -f smoke-actual.csv
docker run --rm -v "$(pwd)":/work calculator:ci python3 batch_runner.py /work/data/smoke-input.csv /work/smoke-results.csv
diff -u data/smoke-results.csv smoke-actual.csv
rm -f smoke-actual.csv