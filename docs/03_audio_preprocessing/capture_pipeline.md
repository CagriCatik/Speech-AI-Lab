# Capture and preprocessing

Capture raw samples, validate metadata, downmix if required, resample with anti-alias filtering, then pass model-compatible frames to VAD or ASR. Avoid repeated lossy conversion between integer and float.

Normalisation is not denoising. Gain applied to noise and speech together leaves SNR unchanged. Automatic gain changes can invalidate calibrated RMS thresholds. Calibrate using the same gain and processing chain used at runtime.

Playback leakage is a special case: for sequential testing, wait for playback completion and account for acoustic tail; for barge-in, use an aligned playback reference and an echo-control strategy. A fixed delay is not acoustic echo cancellation.

Retain raw audio only when permitted; make diagnostic persistence optional and bounded.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
