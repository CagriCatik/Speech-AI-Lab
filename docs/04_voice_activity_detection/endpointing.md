# RMS, Silero and endpointing

Separate frame classification from recording and turn endpointing. A VAD decides whether a frame contains speech; an endpoint detector integrates decisions over time.

| Method | Strength | Limitation |
| --- | --- | --- |
| RMS threshold | Cheap, explainable, no model | Sensitive to noise and gain |
| Silero VAD | Speech-oriented neural classification | Model-specific framing, state and runtime requirements |

Calibrate RMS using representative background-only recordings. Estimate an upper noise percentile, add a margin, and validate against quiet speech. Use separate onset and release thresholds if hysteresis is needed. No threshold is universally valid.

A typical state machine is WAITING → SPEECH → HANGOVER → COMPLETE. Keep a bounded pre-roll buffer so onset confirmation does not truncate initial phonemes. Configure onset deadline, minimum speech duration, trailing silence and absolute recording deadline separately. Compute durations from frame counts or monotonic time, not loop iterations.

Silero integration must respect the selected model revision's sample-rate and frame-length contract. Maintain recurrent state across contiguous frames; reset it at interaction boundaries. Keep the neural classifier separate from microphone I/O.

Test no speech, immediate speech, short impulses, intermittent pauses, continuous speech, cancellation and repeated turns. Hardware-free tests inject frame decisions and fake clocks.

Reference: [Silero VAD](https://github.com/snakers4/silero-vad).

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
