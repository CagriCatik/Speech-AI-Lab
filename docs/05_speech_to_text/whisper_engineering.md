# Whisper and faster-whisper

Whisper is an encoder-decoder ASR model; faster-whisper uses CTranslate2 for inference. Treat backend, model revision, language, beam size, precision and decoding options as explicit configuration. Do not confuse internal segmentation with live streaming.

For a local runtime, preload the model once, keep its ownership within the adapter or worker and release resources on shutdown. Convert audio to the expected representation before inference. Consume the full segment iterator inside the adapter when using faster-whisper; timing only the initial transcribe call may exclude decoding work.

Return transcript text, segments and available timing metadata without leaking backend-specific objects into orchestration. Distinguish silence/no transcript from model failure. Evaluate hallucinations on silence and noise, language selection, short commands, names and accents.

Benchmark cold start separately from warmed inference. Use identical clips and decoding settings when comparing CPU and CUDA. Measure WER/CER and elapsed time, not just model size.

References: [Whisper](https://github.com/openai/whisper), [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [CTranslate2](https://github.com/OpenNMT/CTranslate2).

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
