# Spoken intent pipeline

Add semantic interpretation after ASR rather than creating a second capture runtime. The pipeline is Audio → ASR → Transcript → Intent candidate → Dialog resolver → Validated action or clarification.

A transcript is evidence, not an instruction to execute blindly. Preserve the raw transcript and normalized text; record intent and slot decisions separately. Evaluate exact intent match, slot accuracy and task success alongside WER.

Use a deterministic resolver for missing fields and bounded conversation state. For ambiguous commands, generate a clarification instead of guessing. Optional TTS feedback uses the existing synthesis port.

Test transcript substitutions that preserve meaning versus substitutions that change the action, e.g. left versus right. Keep all actions in the reference implementation simulated.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
