#!/bin/sh
# I008: regenerate every stored output, table and number of report.md that is the builder's.
# Numbers marked (review) in report.md come from the reviewer's scripts under review/.
# Run from this folder. About 45 minutes on two free cores. With --fresh the
# stored histories are deleted first; without it finished histories are kept
# (an interrupted campaign resumes where it stopped).
set -e
make -C ../../models/M01-rd-spots
python3 ../../models/M01-rd-spots/test_rd1d.py
python3 ../../lib/test_subsystems.py
python3 ../../lib/test_zones.py                                        # the zone measure (moved to lib/ after the review)
mkdir -p analysis/out analysis/out_stage2
python3 ../../theory/I008_lag_model.py > analysis/out/lag_model.txt            # the reduced calculation of the theory note
python3 ../../theory/I008_lag_model.py designs > analysis/out/lag_model_designs.txt   # its calibrations for the two designs
if [ "$1" = "--fresh" ]; then rm -f runs/out/*.npz; fi
# first stage (prereg.md): histories under +3 (H3) and +1 (H1)
python3 runs/run.py runs/configs.json --jobs 2 --outdir runs/out
python3 analysis/analyse.py runs/configs.json runs/out analysis/out > /dev/null
python3 analysis/describe.py runs/configs.json runs/out analysis/out > /dev/null
# second stage (prereg_addendum.md): histories under +7 (H7); H1 is reused
python3 runs/run.py runs/configs_stage2.json --jobs 2 --only H7 --outdir runs/out
python3 analysis/analyse.py runs/configs_stage2.json runs/out analysis/out_stage2 > /dev/null
python3 analysis/describe.py runs/configs_stage2.json runs/out analysis/out_stage2 > /dev/null
python3 analysis/posthoc.py runs/out analysis/out_stage2 > /dev/null                 # post hoc tables
