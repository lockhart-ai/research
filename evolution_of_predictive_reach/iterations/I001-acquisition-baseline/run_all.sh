#!/bin/sh
# I001: regenerate every stored output, table and number of report.md.
# Run from this folder. About 25 minutes on two cores, plus about 15 for the analysis.
set -e
make -C ../../models/M01-rd-spots
python3 ../../models/M01-rd-spots/test_rd1d.py
python3 ../../lib/test_subsystems.py
python3 ../../lib/test_mi.py
python3 runs/run.py runs/configs.json all --outdir runs/out            # simulations and sample tables
mkdir -p analysis/out
python3 analysis/analyse_mi.py runs/out runs/conditions.json analysis/out/mi.json --perm 3
python3 analysis/analyse_records.py runs/out runs/conditions.json analysis/out/records.json --perm 3
# post hoc control, added after the pre-registered analysis was seen
python3 analysis/analyse_mi.py runs/out runs/conditions_far.json analysis/out/mi_far.json --perm 3 --leads=-8,-6,6,8 --systems sub,patch,gap
python3 analysis/make_tables.py runs/out runs/conditions.json analysis/out/mi.json analysis/out/records.json analysis/out analysis/out/mi_far.json
