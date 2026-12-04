# Speech regression testing

Separate deterministic orchestration tests from acoustic and model evaluation. Unit tests use fake TTS/STT, deterministic frame decisions, fake clocks and in-memory audio sinks. Integration tests exercise actual model and device adapters with explicit availability checks.

A hardware-free acoustic test can synthesize or load licensed speech, mix a controlled noise signal, verify RMS/SNR/clipping/duration, run ASR and compare text against a reference. It validates processing and recognition, not real room acoustics or physical device routing.

A synthetic test case contains ID, input text or audio, expected transcript or intent, comparison policy and timeout. Collect component timings, raw and normalized text, failure category and optional diagnostic audio. Store machine-readable JSON or XML reports with a versioned schema. Use generic report adapters rather than embedding test-platform dependencies into the core.

Exercise silence, malformed WAV, wrong sample rate, clipping, playback failure, no response, false onset, delayed speech, continuous speech, empty transcription, model timeout and cancellation. Never let a skipped hardware test count as evidence that physical integration passed.

Suggested failure categories: INPUT_INVALID, DEVICE_ERROR, SYNTHESIS_ERROR, NO_SPEECH, CAPTURE_TIMEOUT, RECOGNITION_ERROR, TEXT_MISMATCH, INTENT_MISMATCH and CANCELLED.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
