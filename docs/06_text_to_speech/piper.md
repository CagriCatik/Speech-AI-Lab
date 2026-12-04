# Piper and lightweight neural TTS

Piper is a local neural synthesis system based on VITS-style models. VITS combines latent-variable modelling, normalizing flows, duration modelling and adversarial waveform generation. The original VITS paper is an architecture reference; individual Piper checkpoints may differ in configuration.

A deployment typically requires an ONNX voice model and corresponding voice configuration. Text is normalized and phonemized using the voice's supported conventions; phoneme IDs feed the model. Output sample rate belongs to the voice configuration, not a global constant.

Use voice-specific configuration and model files from matching releases. Check language, speaker selection, pronunciation of numerals and abbreviations, and model licence. Separate synthesis output from playback. Do not assume that Python APIs or CLI flags remain identical across versions.

Benchmark short phrases and long sentences on CPU with fixed thread settings. Measure startup and warmed synthesis separately; compare perceptual quality with more computationally intensive systems. A lightweight model is useful for fast feedback, regression stimuli and resource-constrained systems, but quality and language support must be evaluated per voice.

References: [Piper](https://github.com/OHF-Voice/piper1-gpl), [VITS paper](https://arxiv.org/abs/2106.06103).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
