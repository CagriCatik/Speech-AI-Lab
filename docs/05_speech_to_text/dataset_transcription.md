# ASR-assisted dataset preparation

ASR is a labelling aid, not ground truth. For TTS training, transcript errors can teach incorrect pronunciation or text/audio alignment. Generate timestamped hypotheses, inspect boundaries, remove unsuitable clips, correct text with human review and retain provenance.

A segmentation manifest should contain stable utterance ID, source recording ID, start/end offsets, relative audio path, transcript, language and review status. The downstream training manifest may use a narrower schema. Preserve the full audit manifest separately.

Reject inverted timestamps, out-of-range segments, empty text, clipping, unusable noise and unexpected overlapping speakers. Keep pauses appropriate for natural speech. Do not choose a universal clip length without checking codec and training context constraints.

Split source sessions before producing train/validation/test sets. Use a held-out transcript set to evaluate ASR labelling quality. Document the ASR model revision and decoding options.

Practical reference: the public [MOSS-TTS-NANO](https://github.com/CagriCatik/MOSS-TTS-NANO) adaptation contains scripts/transcribe_whisper.py and scripts/segment_to_jsonl.py. Inspect their CLI help before executing; this article does not assert their runtime behaviour beyond the documented workflow.
