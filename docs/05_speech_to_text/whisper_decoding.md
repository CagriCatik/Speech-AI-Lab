# Whisper architecture and decoding

Whisper uses a Transformer encoder-decoder trained on multilingual audio and text. The original implementation resamples input to 16 kHz and operates on log-Mel features over windows of up to 30 seconds; feature dimensions depend on the checkpoint. Do not hard-code a Mel dimension across model families.

The decoder uses special tokens for language, task and timestamps. Transcription and translation are distinct tasks. Language hints can help short commands but incorrect hints can harm multilingual audio. Decoder tokens are not necessarily complete words.

Greedy decoding chooses a locally preferred token; beam search tracks multiple partial sequences. Beam width, length treatment, temperature fallback and suppression rules affect output and latency. Higher beam width is not guaranteed to improve a particular corpus. Context from preceding segments can improve consistency but can also propagate errors.

Whisper's offline window processing should not be advertised as native low-latency streaming. A rolling-window system needs overlap, stable-prefix commitment and an explicit policy for revised hypotheses.

For faster-whisper, consume the segment iterator before ending a wall-clock measurement. Compare fixed language, beam and VAD settings across backends. Evaluate silence separately to detect hallucinations.

Primary references: [Whisper paper](https://arxiv.org/abs/2212.04356), [OpenAI implementation](https://github.com/openai/whisper), [faster-whisper](https://github.com/SYSTRAN/faster-whisper).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
