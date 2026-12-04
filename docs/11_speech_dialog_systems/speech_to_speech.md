# Cascaded and native speech-to-speech systems

A cascaded system exposes ASR text, semantic interpretation and TTS as separate stages. It is easier to debug, replace and evaluate individually, but transcription may discard prosody and overlapping speech cues. A native speech-to-speech architecture may process or generate audio representations directly, but can still contain text or intermediate reasoning internally.

Compare architectures by interface rather than marketing labels: accepted modalities, incremental input/output, interruption semantics, context persistence, response control and observability. A model that accepts audio is not necessarily full-duplex.

For full-duplex operation, maintain concurrent capture and playback, turn ownership, echo handling and cancellation. Distinguish user speech from echo and background talkers. When a new turn supersedes an old one, discard stale output using generation IDs.

Evaluate time to first response audio, interruptions, recovery, simultaneous speech, task success and reproducibility. Use a deterministic action validator outside the model for any external operation. Do not infer native streaming support merely from a demonstration video.

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
