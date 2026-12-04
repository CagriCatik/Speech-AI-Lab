# Roadmap

- Phase 1: chapter structure and introductory engineering notes.
- Phase 2: detailed audio, VAD, STT and TTS tutorials with primary references.
- Phase 3: model-independent audio and inference interfaces, fake adapters and unit tests.
- Phase 4: local model adapters and reproducible benchmarks.
- Phase 5: real-time dialogue and spoken intent reference applications.

## Architecture constraints

Applications depend on orchestration, orchestration on typed ports, and model/device adapters implement ports. No model-specific imports in core orchestration. Keep functions single-purpose. Inject clocks, audio devices and inference engines. Validate audio metadata at boundaries. Test cancellation, timeout, malformed data, queue overflow and adapter replacement.

## Benchmark contract

Record model revision, backend, hardware, device, precision, dataset licence, language, audio format, warm-up, repetitions and decoding configuration. Store raw observations before summarising latency percentiles, WER, CER, RTF and resource consumption. No fabricated results.
