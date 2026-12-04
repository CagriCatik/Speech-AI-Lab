# Adaptive VAD calibration

## Calibration procedure

Capture background-only frames using the actual microphone, gain, channel conversion and sample rate. Compute RMS for each frame and choose a robust noise estimate such as the 95th percentile. A threshold expressed in dBFS can be derived by adding a configurable margin to that estimate. Example: -48 dBFS noise percentile + 12 dB margin = -36 dBFS onset threshold. This is illustrative, not a universal setting.

Use a lower release threshold than onset threshold to reduce state oscillation. For example, -40 dBFS release with -36 dBFS onset. Confirm onset across several frames and retain pre-roll. Use separate trailing-silence and absolute-turn deadlines.

Adapt the noise estimate only during reliably non-speech intervals. Freeze updates during speech, hangover and playback leakage. Bound threshold movement and report saturation or calibration failure. Otherwise sustained speech may be learned as noise.

## Neural VAD

Silero predicts speech likelihood under its model-specific frame contract. Keep its recurrent state local to each contiguous stream. Reset on a new recording or discontinuity. A probability threshold is a model decision parameter, not dBFS; tune it separately. The endpoint state machine remains independent of the classifier.

## Evaluation

Create labelled intervals for quiet speech, impulses, music, stationary and changing noise, playback leakage, pauses and no-speech cases. Measure onset truncation, false onset, missed speech and endpoint latency. Evaluate on separate recordings from calibration. Do not count a quiet room calibration as robust acoustic validation.

Reference: [Silero VAD](https://github.com/snakers4/silero-vad).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
