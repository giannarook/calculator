# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [8346251cc4beaaa5a33d761fb192a5ac612ca451]
- Reused lab files, tests and examples: [calculator.py, check.sh, ci.yml, Dockerfile, exam.uraz, keep-demo.log, math_exam.py, README.md, release.yml, run.sh, test_calculator.py]
- Feature branch and PR: [coursework, PR pending]
- Self-review: [Pending Step 4]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missinsg requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R5, test_batch_calculator.py/test_process_calculation]
- Expected result and actual failure: [Expected test_batch_calculator to run with no issues, got an AssertionError]
- Before/fix commits: [28014ca1021ea77dd67e5a4fe5cffd2df56a1992/a9810b5000c6382c7f13c5fcaf56644ce17492ab]
- Failing/passing local runs: [python3 -m pytest, outcome/logs in evidence/]
- Failing/passing CI runs: [CI URL: https://github.com/giannarook/calculator/actions/runs/48357331142/job/148494050008#step:5:71, CI log and PR docs in evidence/]
- CI diagnosis: [ci.yml workflow automatically ran the test, ubuntu, install the test tools and run the tests, failed step was in test_batch_calculator at line 11 (pic of logs in evidence/)]
- Cause and implementation fix: [In the code with the failing test, my test_batch_calculator was testing the process_calculation function with "DIVIDE_BY_ZERO" as the error, rather than the actual "DIVISION_BY_ZERO." I didn't test before committing and when the CI failed with the error message I quickly fixed it and pushed it with the new change in a commit.]

## 3. Repeatable checks and local hook

- Common check script: [h-drive/calculator, ./check.sh, runs automatically after a commit is pushed]
- Prerequisites and hook installation: [calculator/.git/hooks/pre-commit holds the run path for the script (#!/bin/sh ./check.sh]
- Blocked commit attempt: [added the test_calculator.py then committed with a short message (I changed one of the values for the test_divide function for it to fail), pre-commit hash: a9810b5000c6382c7f13c5fcaf56644ce17492ab]
- Permitted commit after the fix: [git add _ and git commit -m "" with a passing test, hash: f4116a161cbc251fa93d34ecdfd99e59f2cefced]
- Hook limitations and independent CI checks: [Hooks give early feedback so they cannot show the full picture as code could be passed through the hooks causing an error in the CI checks. The CI checks are unavoidable so they are a foolproof method of testing.]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [python3 batch_runner.py data/mixed.csv mixed-results.csv, evidence photo of terminal output in evidence folder]
- Container build/run commands and image tag: [docker build -t calculator:ci ., docker run --rm -v "$(pwd)":/work calculator:ci python3 batch_runner.py /work/data/normal.csv /work/results.csv]
- Input/output transfer: [-v allows my calculator folder to be accessible in the container and when results.csv is accessed, it is only linked so when the container is deleted the file stays on my system. In the Dockerfile, I have copied all the python calculator files.]
- Mixed-run interpretation: [The mixed run records 4 errors, two invalid number, one unknown operation, and one division by zero. Specifically, the DIVISION_BY_ZERO error is produced because that specific case contains a zero for the second input, causing a divison error.]
- Python version and Docker environment: [python 3.11, podman version 4.9.3]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [4636705fb8e90aaa0012fe26581732de7f2be7bc, CI URL: https://github.com/giannarook/calculator/actions/runs/48849334633/job/150210229352, and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [All CI Jobs passed: check.sh, docker build -t calculator:ci, and the container smoke-test (smoke.sh)]
- Smoke fixture and expected-output check: [smoke.sh, smoke/smoke-input.csv, smoke/smoke-result.csv were all added. Both CSV files mimic the original files in data/ (normal, mixed and their respective results); smoke.sh runs batch_runner in the calculator:ci container and compares the generated results from the batch_runner with the predetermined results I wrote (smoke/smoke-results.csv) using diff]
- Failure handling: [Because Github Actions run sequentially, if any of the jobs before docker build runs the test fails immediately and produces an error message at the specific step it fails on. Before I got my passing CI, my smoke.sh script contained a couple of directory mistakes causing the CI Job to fail.]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
