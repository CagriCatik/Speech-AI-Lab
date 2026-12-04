# Signal diagnostics

RMS = sqrt(mean(x²)). For normalized floating-point PCM, dBFS = 20 log10(RMS), with silence represented separately or floored only for display. Peak amplitude detects clipping risk; RMS measures average energy and does not distinguish speech from noise.

Use a Hann-windowed STFT to inspect changing frequency content. At 16 kHz, a 512-point FFT gives 31.25 Hz bin spacing; window duration is 32 ms. Zero padding interpolates the spectrum but does not improve physical resolution.

For synthetic noise injection, scale a noise segment by RMS(signal) / (RMS(noise) × 10^(SNR_dB/20)). Reject zero-energy noise. Check the mixture for clipping; if global gain is needed, apply it consistently and record the gain. SNR cannot generally be recovered from a real mixture without a reference.

Recommended diagnostics: waveform, spectrogram, RMS envelope, clipping ratio, duration and known synthetic SNR. These are engineering measurements, not perceptual speech quality scores.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
