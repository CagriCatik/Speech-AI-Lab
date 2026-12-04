# Speaker embeddings and voice conditioning

Speaker embeddings compress acoustic evidence about a speaker into a vector. Cosine similarity compares vector direction; it is not an identity probability. Channel, language, noise and recording duration can affect similarity. Thresholds require calibration with representative consented data.

Reference-conditioned TTS may use a speaker embedding, acoustic prompt tokens or a combination. Voice cloning is distinct from speaker verification: synthesis aims to generate speech with selected characteristics while verification estimates whether two samples correspond to the same speaker.

Evaluate intelligibility, naturalness and speaker similarity separately. A high embedding similarity does not establish human-perceived identity or speech quality. Use multiple reference recordings where permitted, held-out texts and consistent embedding extraction. Document reference duration and acoustic conditions.

Restrict examples to the user's own or expressly licensed voices. Avoid publishing reference recordings or identifiable embeddings without permission.

Reference: [ECAPA-TDNN](https://arxiv.org/abs/2005.07143).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
