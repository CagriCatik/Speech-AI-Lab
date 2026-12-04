# Neural audio codecs and residual vector quantization

A neural audio codec maps waveforms into a lower-rate latent sequence, quantizes that sequence into discrete symbols and reconstructs audio with a decoder. Unlike PCM, codec tokens are indices into learned codebooks.

In residual vector quantization (RVQ), the first quantizer approximates a latent vector z; subsequent quantizers approximate the residual:

~~~text
r0 = z
q_i = nearest_codeword(r_(i-1), C_i)
r_i = r_(i-1) - q_i
z_hat = sum_i q_i
~~~

With K codebooks of M entries and F latent frames per second, the idealized fixed-width token payload is F × K × ceil(log2(M)) bits/s, ignoring framing and entropy coding. For F=50, K=8, M=1024, the payload is 4000 bits/s. This example does not describe any specific model.

Increasing the number of active codebooks can improve reconstruction in appropriately trained codecs, but also raises bitrate and token generation cost. Codec reconstruction quality, semantic content and speaker preservation are separate evaluation axes.

In TTS, a language or acoustic model predicts codec tokens conditioned on text; the decoder generates audio. Preserve codebook ordering, frame layout, tokenizer version and special-token conventions. An arbitrary codec cannot replace another without compatibility.

References: [SoundStream](https://arxiv.org/abs/2107.03312), [EnCodec](https://arxiv.org/abs/2210.13438).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
