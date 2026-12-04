# Local TTS service architecture

Use a transport adapter (CLI or HTTP), application service, synthesis port, runtime manager and model-specific adapter. The application validates text size and supported voice options and translates failures into stable error responses. The manager controls loading, concurrency and shutdown.

Streaming must distinguish audio format metadata, first chunk, final chunk and error. Cancellation should release the generator and runtime reservation even if the client disconnects. Avoid buffering an unbounded generated waveform in the transport layer.

A readiness endpoint should indicate whether the selected model can accept work; process liveness is not readiness. Use bounded request queues, explicit timeouts and structured logs without storing private prompts by default.

Test with a fake runtime: invalid request, startup failure, concurrent request, interrupted stream, timeout, model-load failure and resource release. Integration tests exercise actual model loading separately.

Reference implementation: [MOSS-TTS-NANO server](https://github.com/CagriCatik/MOSS-TTS-NANO/tree/main/server).
