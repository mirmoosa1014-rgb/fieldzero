# Evaluation

The full experiment evaluates 80 scenario runs and 240 method/run combinations. RMSE is computed per run and then averaged across 20 seeds; the README does not substitute a pooled RMSE. MAE, signed mean error, false-positive and false-negative event counts are also recorded. The event threshold is an invented 40 ppm value. The event convention is reading >= threshold; truth uses the identical convention.

A two-sample oracle checks error and threshold accounting. Solver tests use independently known linear equations. Coefficient recovery is checked against the synthetic response. Determinism, iterator provenance, invalid seeds and measurements, hidden test references, validation selection and split disjointness are tested. HTTP tests verify data routes and rejection of path traversal.

The scientific figure shows mean RMSE, per-run downstream errors, the reversed-response trace at predetermined seed 300, and every learned-minus-offset paired RMSE difference. The failure trace is not selected for the largest error: seed 300 is used for all demo conditions. Test data do not tune candidate parameters.

Reproduction is deterministic in a fixed Python/platform environment; last-bit differences may occur across math libraries. The signal generator is deliberately simple and the fitted family includes the true nominal bias form. Hot-condition success is consequently not evidence of safe extrapolation. Aging and reversal results reveal two ways the simulator can depart from the training assumptions.
