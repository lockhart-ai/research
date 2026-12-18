#!/bin/sh
# I002: regenerate every stored output, table and number of report.md.
# Run from this folder. About 40 minutes on two cores.
set -e
make -C ../../models/M01-rd-spots
python3 ../../models/M01-rd-spots/test_rd1d.py
python3 ../../lib/test_subsystems.py
python3 runs/run.py runs/configs.json --jobs 2 --outdir runs/out     # base histories, forks, arms, measures
mkdir -p analysis/out
python3 analysis/analyse.py runs/out analysis/out                    # contrasts and intervals
python3 analysis/summarise.py analysis/out                           # the tables the report quotes
