"""Regenerate the cross-experiment tables and key claims on pages 1, 5 and 7."""
from pathlib import Path
import csv
import sys
from collections import defaultdict
from statistics import fmean, median

def report(directories):
    groups=defaultdict(list)
    for directory in directories:
        with (Path(directory)/'runs.csv').open(encoding='utf-8') as stream:
            for row in csv.DictReader(stream):
                groups[row['case']].append(row)
    def column(case,label):
        return [float(r[label]) for r in groups[case]]
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['case','runs','S','B','median_h90','low_h90','high_h90','mean_q','pair_q','mean_useful_power','min_power','max_power','mean_zero_occupancy','mean_upgrades','mean_losses','reached12','median_hit12_if_reached'])
    for case in sorted(groups):
        rows=groups[case]
        h=column(case,'h90')
        w=column(case,'load')
        reached=[v for v in column(case,'hit12') if v>=0]
        avg=lambda key: fmean(column(case,key))
        writer.writerow([case,len(h),rows[0]['S'],rows[0]['B'],median(h),min(h),max(h),
                         avg('mean_q'),avg('pair_q'),avg('load'),min(w),max(w),
                         avg('zero_occupancy'),avg('upgrades'),avg('downgrades'),len(reached),
                         median(reached) if reached else ''])
    if 'parts' in groups and len(groups['parts'])==16:
        for key in ('h90','mean_q','hit12'):
            assert min(column('parts',key))>0
        assert all(int(a['upgrades'])<int(a['downgrades']) for a in groups['parts'])

if __name__=='__main__':
    report(sys.argv[1:] or ['runs','parts_runs','controls'])
