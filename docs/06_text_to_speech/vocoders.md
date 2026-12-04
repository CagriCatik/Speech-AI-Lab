# Waveform generation and vocoders

A vocoder reconstructs waveform samples from a conditioning representation such as a Mel spectrogram. It must not be confused with the text frontend or acoustic model. Codec decoders and classical Mel-conditioned vocoders have related waveform-generation roles but different interfaces.

WaveNet models waveform samples autoregressively with dilated causal convolutions. Sequential sample generation can be expensive. HiFi-GAN uses a generator and adversarial discriminators to produce waveforms in parallel from conditioning features. Multi-period and multi-scale discrimination target complementary waveform structure.

| Approach | Conditioning | Main consideration |
| --- | --- | --- |
| Griffin-Lim | Magnitude spectrogram | Iterative phase estimation |
| WaveNet | Acoustic features and previous samples | Sequential generation |
| HiFi-GAN | Acoustic features | Learned parallel generation |
| Neural codec decoder | Quantized latent sequence | Codec-specific compatibility |

For Mel-conditioned synthesis, match FFT size, hop, window, Mel scaling, frequency bounds, log convention and sample rate with training. Incorrect feature conventions can degrade sound even when tensor shapes match.

Evaluate periodic artifacts, clipping, spectral distortion, intelligibility, latency and listening quality. Waveform error alone is not a reliable perceptual score.

Primary references: [WaveNet](https://arxiv.org/abs/1609.03499), [HiFi-GAN](https://arxiv.org/abs/2010.05646).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
