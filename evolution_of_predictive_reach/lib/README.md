# Shared measurement code

Estimators and analysis routines used by more than one model: mutual
information and predictive information, semantic information by scrambling,
persistence of subsystems, records left in the environment.

Each routine has a test against a case with a known answer. Estimators of
mutual information are biased at small sample sizes, so each test includes the
sample size at which the routine is used.

| File | What it measures | Test |
| --- | --- | --- |
| `mi.py` | mutual and predictive information | `test_mi.py` |
| `subsystems.py` | runs of a field above a threshold, and their tracks | `test_subsystems.py` |
| `zones.py` | counts and field sums in the edge and middle zones of regions on a ring (added after I008's review) | `test_zones.py` |
| `frontier_null.py` | the neutral null for a frontier | `tests/test_frontier_null.py` |
