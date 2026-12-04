# Speech to Text

## Engineering notes

ASR converts audio into text. CTC, transducers and encoder-decoder models have different alignment and decoding properties. Whisper and faster-whisper provide useful batch baselines; chunking alone does not guarantee streaming semantics.

## Practical investigation

Compare Whisper backends with fixed decoding settings and multilingual reference transcripts.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Whisper and faster-whisper](whisper_engineering.md)

## Additional studies

- [ASR-assisted dataset preparation](dataset_transcription.md)

## Architecture and fundamentals

- [CTC, transducers and encoder-decoder ASR](asr_architectures.md)
- [Whisper architecture and decoding](whisper_decoding.md)
