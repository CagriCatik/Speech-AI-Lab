# Text to Speech

## Engineering notes

TTS maps text to acoustic representations or waveform tokens and ultimately audio. Separate text normalisation, synthesis and playback. Compare Piper, Qwen3-TTS and MOSS-TTS using model-specific supported inputs.

## Practical investigation

Measure synthesis latency, first playable audio, real-time factor and listening quality using identical prompts.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Local TTS model adapters](local_tts.md)

## Additional studies

- [MOSS-TTS-Nano case study](moss_nano.md)
- [Codec-based TTS fine-tuning](codec_finetuning.md)

## Architecture and fundamentals

- [Piper and lightweight neural TTS](piper.md)
- [Qwen3-TTS and voice conditioning](qwen3_tts.md)
- [Neural audio codecs and residual vector quantization](neural_audio_codecs.md)
- [Waveform generation and vocoders](vocoders.md)
