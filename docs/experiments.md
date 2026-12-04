# Experimental notebook laboratory

The notebooks accompany the engineering chapters with controlled experiments, plots, assertions and investigation tasks. They are hosted as Jupyter notebooks in the repository; this static site links to them rather than pretending to execute them.

Install the notebook requirements and run `jupyter lab` locally. Synthetic experiments run without models or network. Model benchmarks need explicitly provisioned local weights and runtime dependencies.

| Experiment | Execution |
| --- | --- |
| [Sampling and aliasing](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/01_audio/01_sampling_aliasing.ipynb) | Synthetic experiment |
| [PCM quantization](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/01_audio/02_quantization.ipynb) | Synthetic experiment |
| [STFT time-frequency resolution](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/01_stft.ipynb) | Synthetic experiment |
| [Controlled noise and SNR](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/02_noise_snr.ipynb) | Synthetic experiment |
| [Energy VAD calibration](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/03_vad/01_energy_calibration.ipynb) | Synthetic experiment |
| [Endpointing and hangover](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/03_vad/02_endpointing.ipynb) | Synthetic experiment |
| [CTC alignment paths](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/01_ctc_paths.ipynb) | Synthetic experiment |
| [Local Whisper decoding benchmark](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/02_whisper_benchmark.ipynb) | Manual model run |
| [Residual vector quantization](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/01_rvq.ipynb) | Synthetic experiment |
| [Piper local synthesis benchmark](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/02_piper_benchmark.ipynb) | Manual model run |
| [WER and CER](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/06_evaluation/01_wer_cer.ipynb) | Synthetic experiment |
| [Latency budget and percentiles](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/06_evaluation/02_latency.ipynb) | Synthetic experiment |
| [RTP-like jitter buffer simulation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/07_streaming/01_jitter_buffer.ipynb) | Synthetic experiment |
| [Adaptive echo cancellation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/07_streaming/02_nlms_echo.ipynb) | Synthetic experiment |
| [Hard and soft clipping](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/01_clipping.ipynb) | Synthetic experiment |
| [Noise and SNR estimation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/02_noise_and_snr.ipynb) | Synthetic experiment |
| [Crackle and dropout detection](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/03_crackle_and_dropouts.ipynb) | Synthetic experiment |
| [Harmonic distortion and electrical hum](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/04_spectral_distortion.ipynb) | Synthetic experiment |
| [Signal levels, crest factor and DC offset](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/05_levels_and_dc.ipynb) | Synthetic experiment |
| [Controlled clipping benchmark](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/06_quality_benchmark.ipynb) | Synthetic experiment |
| [Analyse a saved WAV recording](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_audio_quality/07_recording_diagnostics.ipynb) | Synthetic experiment |

No measured model results are committed. Notebook outputs are deliberately cleared in source control.

## Advanced local model experiments

- [03 microphone manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/01_audio/03_microphone_manual.ipynb) — manual, local prerequisites required.
- [03 silero comparison manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/03_vad/03_silero_comparison_manual.ipynb) — manual, local prerequisites required.
- [03 model device matrix manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/03_model_device_matrix_manual.ipynb) — manual, local prerequisites required.
- [04 multilingual noise manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/04_multilingual_noise_manual.ipynb) — manual, local prerequisites required.
- [03 qwen3 inference manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/03_qwen3_inference_manual.ipynb) — manual, local prerequisites required.
- [04 moss backend comparison manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/04_moss_backend_comparison_manual.ipynb) — manual, local prerequisites required.
- [01 llamacpp manual](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_intent/01_llamacpp_manual.ipynb) — manual, local prerequisites required.
