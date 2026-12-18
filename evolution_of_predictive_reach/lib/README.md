# Shared measurement code

Estimators and analysis routines used by more than one model: mutual
information and predictive information, semantic information by scrambling,
persistence of subsystems, records left in the environment.

Each routine has a test against a case with a known answer. Estimators of
mutual information are biased at small sample sizes, so each test includes the
sample size at which the routine is used.
