#!/bin/bash
set -e
rm -f smoke-actual.csv
docker run --rm -v "$(pwd)":/work calculator:ci python3 batch_runner.py /work/smoke/smoke-input.csv /work/smoke-actual.csv
diff -u smoke/smoke-results.csv smoke-actual.csv
rm -f smoke-actual.csv