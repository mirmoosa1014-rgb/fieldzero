# 90-second demo

0–15 seconds: Start `python3 -m fieldzero.server`, open localhost:8770, and state that all measurements are synthetic.

15–35 seconds: On nominal response, switch among raw, offset and learned corrections. Explain the temperature-related error and full-run RMSE.

35–55 seconds: Inspect hot conditions and the out-of-training-range message. Explain that extrapolation works only because this simulator retains its response equation.

55–75 seconds: Switch to reversed response and scrub the trace. The learned correction now magnifies error. Compare the full-run table.

75–90 seconds: Export the exact selected replay, then show the 20-seed benchmark figure. Explain that physical validation and real pollutant thresholds are absent.
