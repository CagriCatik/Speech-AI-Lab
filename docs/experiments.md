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

## Signal processing, evaluation and system experiments

- [Mel filter banks and MFCC](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/03_mel_mfcc.ipynb) — synthetic CI experiment
- [Butterworth filter design](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/04_filter_design.ipynb) — synthetic CI experiment
- [Automatic gain control](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/05_agc.ipynb) — synthetic CI experiment
- [Spectral gating](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/02_dsp/06_spectral_gating.ipynb) — synthetic CI experiment
- [VAD threshold ROC and precision recall](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/03_vad/04_threshold_roc.ipynb) — synthetic CI experiment
- [Streaming hypothesis commitment](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/05_streaming_commit.ipynb) — synthetic CI experiment
- [Whisper silence and noise hallucinations](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/06_silence_hallucination_manual.ipynb) — manual model experiment
- [Transform codec reconstruction baseline](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/05_codec_reconstruction.ipynb) — synthetic CI experiment
- [Intent and slot validation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_intent/02_slot_validation.ipynb) — synthetic CI experiment
- [Dialog fault injection](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/09_dialog/02_fault_injection.ipynb) — synthetic CI experiment
- [Queue backpressure](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/07_streaming/03_queue_backpressure.ipynb) — synthetic CI experiment
- [Speaker embedding decision thresholds](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/10_speaker/01_embedding_threshold.ipynb) — synthetic CI experiment
- [Fine-tuning manifest audit](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/11_finetuning/01_dataset_audit.ipynb) — synthetic CI experiment

## Advanced models and end-to-end systems

- [Reference-conditioned Qwen3-TTS](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/06_voice_conditioning_manual.ipynb) — manual / local prerequisites
- [Neural codec reconstruction](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/05_tts/07_encodec_reconstruction_manual.ipynb) — manual / local prerequisites
- [Real speaker embedding comparison](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/10_speaker/02_ecapa_manual.ipynb) — manual / local prerequisites
- [TTS intelligibility proxy](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/06_evaluation/03_pronunciation_manual.ipynb) — manual / local prerequisites
- [Checkpoint evaluation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/11_finetuning/02_checkpoint_evaluation_manual.ipynb) — manual / local prerequisites
- [German MOSS SFT preflight](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/11_finetuning/03_german_sft_plan_manual.ipynb) — manual / local prerequisites
- [Rolling-window Whisper experiment](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/04_stt/07_rolling_asr_manual.ipynb) — manual / local prerequisites
- [Constrained decoding with llama.cpp](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/08_intent/03_constrained_decoding_manual.ipynb) — manual / local prerequisites
- [Barge-in state simulation](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/09_dialog/03_barge_in.ipynb) — synthetic CI
- [Packet loss concealment baseline](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/07_streaming/04_packet_concealment.ipynb) — synthetic CI
- [End-to-end dialog orchestration](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/12_system_tests/01_dialog_pipeline.ipynb) — synthetic CI
- [Speech regression report](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/12_system_tests/02_regression_report.ipynb) — synthetic CI
- [Acoustic loopback measurement](https://github.com/CagriCatik/Speech-AI-Lab/blob/main/notebooks/12_system_tests/03_acoustic_loopback_manual.ipynb) — manual / local prerequisites
