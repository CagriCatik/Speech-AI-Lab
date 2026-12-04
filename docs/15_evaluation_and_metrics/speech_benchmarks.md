# Speech benchmark protocol

Compute corpus WER as total word edit distance divided by total reference words, not the unweighted mean of utterance WER. CER follows the same procedure with character tokens. WER can exceed 100% due to insertions. Define empty-reference policy and record insertion-only cases independently.

Example: reference "open the window", hypothesis "open window" has one deletion and WER = 1/3. Normalisation (case, punctuation, numbers, whitespace, language conventions) must be versioned and applied consistently to reference and hypothesis.

For TTS report synthesis RTF, time to first playable audio, cold-start and warm latency, generated duration, pronunciation observations and listening protocol. MOS requires actual subjective ratings; an ASR-based intelligibility proxy is not MOS.

For VAD report false positives/misses with labelled frames, onset delay and endpoint delay. For complete systems report turn completion, timeout rates, intent success and component latencies. Use p50/p95 with sample counts and describe percentile method.

Store per-case inputs, configuration hash, model revision, hardware, precision, timestamps and metric outputs. Keep raw results immutable. Never mix measured and estimated values.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
