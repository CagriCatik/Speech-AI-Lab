# Codec-based TTS fine-tuning

## Data flow

Licensed recording -> ASR transcript and timestamps -> audited segmentation -> raw JSONL -> codec encoding -> supervised training -> checkpoint -> verification -> export -> deployment validation.

Text tokens describe linguistic input; audio codec tokens represent quantised acoustic information. Training must use the tokenizer and codec revision compatible with the target checkpoint. Do not treat audio token arrays as waveform samples.

The MOSS-TTS-Nano adaptation uses target audio codes and optional reference audio codes. Raw records are resolved relative to the manifest. Example:

~~~json
{"audio":"segments/utt0001.wav","text":"Bitte öffne das Fenster.","language":"de"}
~~~

Use stable utterance IDs and retain source provenance, consent, duration and transcript review status. Split by speaker or recording session before segmentation-derived examples leak across train and evaluation sets. For reference-conditioned training, keep reference and target semantics distinct.

## German experimental configuration

The adaptation README documents 40 epochs, per-device batch size 1, gradient accumulation 4, learning rate 1.5e-5, cosine scheduling, BF16 and maximum sequence length 1024. These are experimental values, not recommended defaults or evidence of successful training. On one process the nominal effective batch size is four examples before accounting for partial batches.

Inspect token truncation and padding, loss by output channel, non-finite gradients, validation loss and fixed-prompt audio samples. Verify pronunciation of compounds, umlauts, numbers and abbreviations. Evaluate held-out speech rather than judging training loss alone.

## Export gates

Verify the checkpoint before export. After export, load the exported model with the intended runtime and run the same evaluation prompts. Compare shape, sample rate, channel count, failure rates, duration, quality and latency. Preserve the checkpoint, exporter revision and runtime versions in the result manifest.

Source: [fine-tuning guide](https://github.com/CagriCatik/MOSS-TTS-NANO/tree/main/finetuning).
