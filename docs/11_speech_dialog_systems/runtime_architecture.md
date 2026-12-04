# Local dialog runtime architecture

A sequential acoustic interaction harness sends a text stimulus through TTS and playback, captures the response with VAD-controlled recording, then transcribes it. This differs from a conversational assistant, which adds semantic interpretation and response generation.

```text
Text stimulus -> TTS -> playback -> external response
                                      |
                                      v
Result <- STT <- endpointed audio <- capture + VAD
```

Use a hexagonal architecture: domain owns immutable audio and result contracts; application owns interaction orchestration; ports describe TTS, playback, capture, VAD, STT and diagnostic persistence; adapters implement devices and model runtimes. Composition selects providers from validated configuration. UI and CLI call the same application use case.

Resolve audio devices and preload models during startup. Record playback start/end, capture start, speech onset/end and ASR completion using monotonic timestamps. Sequential mode starts listening after playback and a configurable guard period; its limitation is missed overlapping speech. Full-duplex mode is a separate capability.

Model each turn as PREPARING, SYNTHESIZING, PLAYING, WAITING_FOR_SPEECH, RECORDING, TRANSCRIBING, COMPLETE or FAILED/CANCELLED. Define cleanup for every terminal path. Cancellation must stop streams and prevent stale results from being published.

Separate debug WAV persistence from VAD and recording. A recorder owns capture and endpointing coordination; a frame classifier does not open devices or save files. Use typed failures for device unavailable, no speech, inference error and timeout. No hardware-dependent imports in domain or application.

Tests inject fake adapters and clocks to verify ordering, cancellation, consecutive turns and cleanup. Device and model integration tests run separately. This is a reference design, not a claim that the repository currently contains a working runtime.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
