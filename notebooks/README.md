# Experimental notebooks

Install `python -m pip install -r requirements-notebooks.txt` and launch `jupyter lab` from the repository root. Open any notebook and use Restart Kernel and Run All. Synthetic experiments require no model weights, microphone, GPU or network. Local model benchmarks require separately provisioned dependencies and checkpoints. They fail explicitly when inputs are missing; no synthetic benchmark result substitutes for model measurements.

| Notebook | Mode |
| --- | --- |
| [Sampling and aliasing](01_audio/01_sampling_aliasing.ipynb) | Synthetic / CI |
| [PCM quantization](01_audio/02_quantization.ipynb) | Synthetic / CI |
| [STFT time-frequency resolution](02_dsp/01_stft.ipynb) | Synthetic / CI |
| [Controlled noise and SNR](02_dsp/02_noise_snr.ipynb) | Synthetic / CI |
| [Energy VAD calibration](03_vad/01_energy_calibration.ipynb) | Synthetic / CI |
| [Endpointing and hangover](03_vad/02_endpointing.ipynb) | Synthetic / CI |
| [CTC alignment paths](04_stt/01_ctc_paths.ipynb) | Synthetic / CI |
| [Local Whisper decoding benchmark](04_stt/02_whisper_benchmark.ipynb) | Local model / manual |
| [Residual vector quantization](05_tts/01_rvq.ipynb) | Synthetic / CI |
| [Piper local synthesis benchmark](05_tts/02_piper_benchmark.ipynb) | Local model / manual |
| [WER and CER](06_evaluation/01_wer_cer.ipynb) | Synthetic / CI |
| [Latency budget and percentiles](06_evaluation/02_latency.ipynb) | Synthetic / CI |
| [RTP-like jitter buffer simulation](07_streaming/01_jitter_buffer.ipynb) | Synthetic / CI |
| [Adaptive echo cancellation](07_streaming/02_nlms_echo.ipynb) | Synthetic / CI |
