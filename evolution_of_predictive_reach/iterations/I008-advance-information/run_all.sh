#!/bin/sh
# I008: regenerate every stored output, table and number of report.md.
# Run from this folder. About 45 minutes on two free cores.
set -e
make -C ../../models/M01-rd-spots
python3 ../../models/M01-rd-spots/test_rd1d.py
python3 ../../lib/test_subsystems.py
python3 ../../theory/I008_lag_model.py > analysis/out_lag_model.txt   # the reduced calculation of the theory note
if [ "$1" = "--fresh" ]; then rm -f runs/out/*.npz; fi              # without --fresh, finished histories are kept
python3 runs/run.py runs/configs.json --jobs 2 --outdir runs/out     # base histories, forks, arms, measures
mkdir -p analysis/out
python3 analysis/analyse.py runs/configs.json runs/out analysis/out > /dev/null   # calibrations, contrasts, tables
python3 analysis/describe.py runs/configs.json runs/out analysis/out > /dev/null  # secondary description by region history
