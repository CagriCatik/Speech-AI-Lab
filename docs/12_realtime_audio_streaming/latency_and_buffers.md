# Audio streaming and latency

Keep callbacks short and bounded: copy frames into a preallocated or bounded queue and return. Workers perform VAD, inference and persistence. Define overflow behavior explicitly; silent frame loss corrupts temporal assumptions.

Track sample offsets and monotonic timestamps. Separate capture buffering, endpoint delay, inference, synthesis and playback buffering. A 20 ms frame does not imply 20 ms end-to-end latency.

Sequential interaction is simpler to validate than full duplex. Barge-in requires stopping playback, handling echo and invalidating stale synthesis or inference results. Associate events with a turn ID. Do not allow late worker results to change a newer turn.

Stress queue overflow, slow consumers, shutdown with a full queue, device disconnect and cancellation during inference.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
