# Local TTS model adapters

Keep text normalisation, synthesis and playback distinct. A synthesis request contains text plus supported language/voice options; the result contains audio and metadata. Provider-specific options belong to adapter configuration.

Piper is a useful lightweight local baseline. Qwen3-TTS and MOSS-TTS families are candidates for neural synthesis experiments. Do not assume identical voice cloning, streaming or language capabilities across revisions. Record checkpoint, runtime, device, speaker configuration and licence before testing.

Measure model load time, synthesis completion, first playable audio and playback duration independently. For a batch-only engine, first playable audio may be available only after synthesis completes. RTF = synthesis seconds / generated audio seconds.

Model comparisons require the same text set, language and evaluation protocol. Include punctuation, numbers, abbreviations, long sentences and German/English/Turkish prompts. Record pronunciation errors and listening observations without inventing MOS scores. Use only consented voice references.

References: [Piper](https://github.com/OHF-Voice/piper1-gpl), [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS), [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS).

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
