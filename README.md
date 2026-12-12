# FieldZero

**A synthetic sensor-calibration lab showing when a learned correction helps—and when it amplifies error.**

## Problem Statement

An environmental sensor can change its reading as temperature changes, even when the quantity being measured stays the same. A fixed offset cannot remove a temperature-dependent bias. Can a locally fitted calibration model improve readings, and what happens when the sensor response changes after calibration?

FieldZero compares raw measurements, a constant-offset baseline, and a fitted polynomial correction on identical synthetic time series. It includes a deliberate reversed-response failure case and a signal viewer with scrubbing, method comparison, extrapolation flags, and JSON export.

**All data are synthetic. No physical sensor was built or measured. “ppm” and the 40 ppm event threshold are illustrative, not a real pollutant specification or health threshold.**

![Interactive signal viewer](docs/images/desktop.png)

## Run

Python 3.11+; the core simulator, training, tests and server use only the standard library. Run from the repository root:

```sh
git clone https://github.com/mirmoosa1014-rgb/fieldzero.git
cd fieldzero
python3 -m unittest discover -s tests -v
python3 -m fieldzero.server
```

Open **http://127.0.0.1:8770**. Stop with Ctrl+C. If the port is occupied, stop the other local service first. This is a loopback-only, read-only teaching server, not a public deployment. Committed results make the demo usable without training or installing dependencies. It offers four recorded conditions at seed 300; it does not pretend to generate new trials in the browser.

Select a condition and correction, scrub time, or play the recorded trace. Export contains the selected condition/method, fitted model, measurements, and all three prediction arrays. The large number is the selected sample, while table metrics cover the full run.

## Reproduce

```sh
python3 -m fieldzero.experiment --quick
python3 -m fieldzero.experiment
# Optional scientific figures
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-figures.txt
.venv/bin/python scripts/figures.py
# Optional browser checks; start the local server first
npm ci
npx playwright install chromium
npm test
```

Quick mode uses four validation seeds and two test seeds per condition, writing only to ignored `results/quick/`. Full mode uses eight validation seeds and twenty test seeds per condition. Core experiments take seconds on the development machine. Browser and plotting dependencies need a one-time download; experiments then run offline with no API, account, or paid service. Node 20+ is needed only for browser tests.

## Measured results

Mean per-run RMSE, illustrative ppm, over 20 test seeds per condition:

| Condition | Raw | Fixed offset | Learned |
|---|---:|---:|---:|
| Nominal | 4.269 | 3.005 | 0.797 |
| Hot | 12.435 | 9.957 | 0.798 |
| Aging | 8.193 | 5.706 | 4.926 |
| Reversed response | 3.199 | 3.628 | 6.200 |

![Four-panel evaluation from all held-out results](docs/images/evaluation.png)

The learned correction performs well when the same response function persists, including temperature extrapolation in this particular simulator. That does **not** establish reliable extrapolation in real sensors. Aging leaves substantial residual bias. Reversing the temperature response makes learned calibration worse than raw readings. The 40 ppm event-count metrics also show that improved RMSE does not guarantee improvement in every downstream outcome.

## Model and evaluation

Twelve complete calibration runs (seeds 100–111; 2,880 samples) pair noisy sensor readings with independent noisy reference readings. Calibration target is sensor minus reference. Features are an intercept and normalized temperature powers, with degrees 1 or 2. A small ridge-regression system is solved locally; six degree/regularization settings are compared on seeds 200–207. The minimum validation RMSE selects the frozen model before test seeds 300–319 are evaluated in four conditions, producing 240 method/run rows.

The correction function accepts only the observed reading, current temperature, model, and method. It has no access to hidden truth, reference, condition, seed, or future samples. Test truth is used only for evaluation and visualization. Constant-offset calibration uses the same training samples as learned calibration. Every method sees identical observations within each trial.

`results/model.json` records coefficients, feature degree, ridge penalty, training seeds/sample count and training temperature range. `benchmark.json` records all candidate scores, split seeds, summaries and metrics. `metrics.csv` is a flat export; `replays.json` contains one predetermined seed per condition. Figures are generated from those artifacts, not hand-drawn values.

## Assumptions and limits

The sensor is invented: `observed = truth + bias(temperature) + Gaussian noise`. Nominal bias is `2 + 0.4(T−20) + 0.02(T−20)²`; sensor noise standard deviation is 0.8 ppm and reference noise is 0.15 ppm. Temperature itself is noiseless. Each run contains 240 samples spaced 0.25 hours apart. The hot condition adds 12°C; aging adds 0.035 ppm per sample; the reversed condition flips both temperature-dependent terms. No sensor clipping, hysteresis, humidity cross-sensitivity, calibration-reference drift, missing data, or real electronics are modeled.

The experiment intentionally favors a polynomial model in nominal conditions because the synthetic response is polynomial. It demonstrates calibration assumptions and failures, not algorithm superiority on real devices. No statistical significance, physical accuracy, field deployment, or health claims are made.

## Project map and credits

- `fieldzero/core.py`: synthetic plant, least-squares solver, correction and metrics.
- `fieldzero/experiment.py`: training/validation selection and paired evaluation.
- `fieldzero/server.py`, `web/`: explicit read-only routes and interactive instrument view.
- `tests/`: solver oracles, metric accounting, provenance, leakage boundary and HTTP route checks.
- `scripts/`: measured figures and real-browser regression tests.

See [architecture](docs/architecture.md), [model card](docs/model.md), [evaluation](docs/evaluation.md), [plain-language explanation](docs/explain.md), [demo script](docs/demo.md), and [project summary](docs/project-summary.md).

The owner supplied portfolio goals and authorized autonomous selection/publication. Codex selected the scope and implemented the simulation, calibration, experiments, UI, tests and documentation. Review and understand the work before presenting it as personal engineering experience. Visual direction follows **Data Signal** from [TheRollerBlader/motion-graphic-style-library](https://github.com/TheRollerBlader/motion-graphic-style-library), using its instrument palette and typography. No external dataset, pretrained model or copied scientific implementation is used. MIT license.
