#!/bin/sh
# I002: regenerate every stored output, table and number of report.md.
# Run from this folder. About 50 minutes on two cores.
set -e
make -C ../../models/M01-rd-spots
python3 ../../models/M01-rd-spots/test_rd1d.py
python3 ../../lib/test_subsystems.py
rm -rf runs/out/parts                                                # cached histories of an interrupted campaign
python3 runs/run.py runs/configs.json --jobs 2 --outdir runs/out     # base histories, forks, arms, measures
python3 runs/run.py runs/configs_d0x.json --jobs 2 --outdir runs/out # post hoc: 24 more histories for the D0 calibration
python3 runs/run.py runs/configs_d1s.json --jobs 2 --outdir runs/out # post hoc, after review: D1 forked at a switch instant
mkdir -p analysis/out
python3 analysis/analyse.py runs/out analysis/out                    # contrasts and intervals
python3 analysis/summarise.py analysis/out                           # the tables the report quotes
python3 analysis/fit_course.py analysis/out                          # post hoc description of the time course
python3 analysis/after_review.py runs/out analysis/out review/out    # quantities the review asked for (uses two of the reviewer's output files if present)
