# Mathematical foundations

## Sampling and reconstruction

For a bandlimited continuous signal with maximum frequency B, ideal reconstruction requires a sampling frequency greater than 2B. Before downsampling, suppress frequencies above the new Nyquist limit. A 48 kHz to 16 kHz conversion is not merely selecting every third sample unless the signal is already suitably bandlimited.

For N samples x[n], the discrete Fourier transform is:

~~~text
X[k] = sum(n=0..N-1) x[n] exp(-j 2 pi k n/N)
f[k] = k fs/N
~~~

A real-valued waveform has conjugate-symmetric DFT bins. Magnitude describes amplitude distribution and phase describes timing relationships. The FFT is an efficient algorithm for computing the DFT.

## Short-time analysis

Apply a window to overlapping frames before each FFT. A 400-sample window at 16 kHz spans 25 ms; a 160-sample hop spans 10 ms. Window length controls the fundamental time-frequency trade-off. Increasing FFT size through zero padding does not add new measured information.

A Mel filter bank sums weighted spectral power. Log-Mel features compress the dynamic range; MFCCs additionally apply a discrete cosine transform. Do not equate MFCCs with log-Mel spectrograms. Model preprocessing must reproduce the exact feature convention used in training.

## Exercises

1. Generate a 440 Hz tone at 16 kHz and compare spectral leakage with rectangular and Hann windows.
2. Downsample a 10 kHz tone from 48 kHz to 16 kHz with and without filtering. Without filtering, the tone aliases to 6 kHz.
3. Compare a 10 ms and 40 ms window on two closely spaced tones and an impulsive signal.

Reference: [SciPy signal processing documentation](https://docs.scipy.org/doc/scipy/tutorial/signal.html).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
