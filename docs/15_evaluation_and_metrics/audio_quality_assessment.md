# Audio quality assessment

A recording may sound harsh, crackling or noisy despite correct transcription. Separate signal integrity, perceived speech quality, intelligibility and recognition accuracy. Analyse the original recording per channel before normalisation, denoising or resampling.

## Diagnostic matrix

| Defect | Evidence | Limitation |
| --- | --- | --- |
| Hard clipping | Near-full-scale samples, repeated extrema, flat tops | Attenuated clipping may evade amplitude thresholds |
| Soft clipping | Nonlinear peak compression, harmonics of known tones | Speech harmonics are not necessarily distortion |
| Hiss or background noise | Noise PSD, pause-based SNR | VAD mistakes and changing noise bias estimates |
| Crackle | Short impulses, robust derivative or wavelet outliers | Speech plosives may trigger false positives |
| Dropouts | Zero runs, abrupt discontinuities | Silence may be intentional |
| Hum | Persistent 50/60 Hz and harmonic peaks | Speech may overlap these frequencies |
| DC offset | Per-channel sample mean | Short asymmetric signals may bias the mean |
| Codec and resampling artifacts | Spectrogram, controlled reference comparisons | No universal blind detector |
| Echo and reverberation | Delayed correlation, controlled impulse response | Blind estimates are uncertain |

## Measurements

Peak and RMS in dBFS use 20 log10 of amplitude relative to full scale. RMS is not loudness. Crest factor is peak / RMS; silence has no defined crest factor. For integer PCM, preserve the original full-scale mapping. True peak (dBTP) estimates intersample peaks; integrated loudness (LUFS) requires a validated BS.1770 implementation.

Near-full-scale ratio counts samples with absolute amplitude at least 0.999 in normalised PCM. It is an indicator, not proof. Report contiguous runs, channel and timestamps. Thresholds such as 0.1% are provisional and must be calibrated; a short audible defect can be hidden by a long recording.

SNR = 10 log10(P_signal/P_noise). With a known clean signal, measure the injected noise directly. With a single recording and stationary noise, estimate noise power from validated non-speech intervals and subtract it from active mixture power. Return unavailable if the estimate is invalid. THD is RMS harmonic amplitude divided by fundamental amplitude for a known test tone; THD+N includes residual noise. Do not treat speech harmonics as THD.

Use waveform, STFT, Welch PSD and robust transient statistics as complementary evidence. Report uncertainty rather than inventing a diagnosis.

## Perceptual and recognition assessment

| Metric | Reference | Purpose |
| --- | --- | --- |
| NISQA | No | Overall speech quality and impairment dimensions |
| DNSMOS | No | Predicted speech, background and overall quality (model dependent) |
| PESQ / POLQA | Yes | Perceptual speech quality; check licensing and supported conditions |
| ViSQOL | Yes | Perceptual audio similarity |
| STOI / ESTOI | Yes | Speech intelligibility |
| SI-SDR | Yes | Scale-invariant reconstruction quality |
| WER / CER | Transcript | Recognition accuracy, not acoustic quality |

Model scores are predictions, not direct listener ratings. Record model revision, sample rate, preprocessing and supported language/domain. See [NISQA](https://github.com/gabrielmittag/NISQA), [DNS Challenge](https://github.com/microsoft/DNS-Challenge) and [ViSQOL](https://github.com/google/visqol). Model-backed experiments and validated loudness measurement are follow-up work; no model scores are claimed.

## SDS integration

Assess generated TTS before playback and original captured audio before VAD trimming. A second analysis of speech-active segments can supplement the original assessment. Keep quality flags separate from WER/CER and intent accuracy. Record file ID, stage, sample rate, channels, metric units, thresholds, detector version and evidence intervals. A future PASS/WARNING/FAIL policy must be calibrated against target devices and listening tests; missing evidence is UNKNOWN, not PASS.

## Experimental validation

Inject controlled gain, saturation, noise, impulses, zero runs and hum into clean signals; sweep severity. Measure precision, recall, F1, false-positive rate and latency. Synthetic tone results validate mechanics only; use licensed speech and separate speakers/devices for calibration and evaluation. Compare with listening annotations and investigate mixed defects, silence, stereo, attenuation and resampling.

Start with the [experimental notebook laboratory](../experiments.md). Deterministic notebooks require no GPU or network. NISQA, DNSMOS, reference-based intelligibility and quality-versus-WER experiments remain planned.
