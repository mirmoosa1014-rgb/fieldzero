# Model card

Task: estimate synthetic sensor bias from temperature; subtract predicted bias from readings. Features: `[1, x]` or `[1, x, x²]`, x=(temperature−20)/10. Ridge applies only to non-intercept coefficients. Candidate degrees {1,2}, ridge strengths {0,1,100}; selection minimizes mean nominal-validation RMSE. The fitted parameters and exact selected configuration are in `results/model.json` and `results/benchmark.json`.

Labels are observed sensor minus noisy calibration reference. Reference noise is independent of sensor noise. Training consists of 12 complete nominal scenarios, validation of 8 other nominal scenarios, and testing of 20 seeds across 4 conditions. No train/test sample shuffle is used. Preprocessing constants are declared, not learned from test data.

The correction interface excludes truth, condition identifiers, future observations and reference measurements. Both calibrated baselines share the same training runs. A singular calibration matrix raises a clear error. The model is readable JSON and uses no external machine-learning service.

Intended use: educational experiments on synthetic sensor calibration. Not intended: deployed sensor correction, environmental compliance, health decisions, or uncertainty certification. There are no predictive intervals. Temperature is assumed measured without error, and the calibration reference is assumed unbiased. A changed response function breaks calibration; reversed-response tests explicitly demonstrate this.
