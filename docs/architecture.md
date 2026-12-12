# Architecture

Calibration traces feed a small polynomial least-squares solver. Validation selects degree and ridge strength; testing freezes the resulting model. Metrics and representative histories are serialized into committed JSON/CSV. A read-only loopback server serves an explicit route allowlist; the browser displays those histories without retraining or altering them.

Simulation uses seeded Python random generators. Every run generates reference noise, including test runs, so the random sampling sequence is consistent; references are exposed only in calibration output. Prediction receives only current measured temperature and observed sensor value. Truth is confined to scoring and the explanatory reference trace.

The browser keeps family, method and time selection synchronized with the numerical readout. Export records the chosen family/method and underlying values. The result table is full-run, never mislabeled as current-frame metrics. Loading errors disable export. Native labeled controls, keyboard-operable sliders, focus indicators, a live status region and reduced-motion support are included. Line colors have textual legends; the table supplies precise numerical comparisons.

No arbitrary path routing, POST mutations, uploads, cloud calls, or command execution is exposed by the local server. It is not intended for internet deployment. Committed artifacts are trusted repository data; replacing them with arbitrary untrusted files is outside the demo contract.
