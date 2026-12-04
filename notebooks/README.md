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
| [Hard and soft clipping](08_audio_quality/01_clipping.ipynb) | Synthetic / CI |
| [Noise and SNR estimation](08_audio_quality/02_noise_and_snr.ipynb) | Synthetic / CI |
| [Crackle and dropout detection](08_audio_quality/03_crackle_and_dropouts.ipynb) | Synthetic / CI |
| [Harmonic distortion and electrical hum](08_audio_quality/04_spectral_distortion.ipynb) | Synthetic / CI |
| [Signal levels, crest factor and DC offset](08_audio_quality/05_levels_and_dc.ipynb) | Synthetic / CI |
| [Controlled clipping benchmark](08_audio_quality/06_quality_benchmark.ipynb) | Synthetic / CI |
| [Analyse a saved WAV recording](08_audio_quality/07_recording_diagnostics.ipynb) | Synthetic / CI |

## Advanced local model experiments

- [03 microphone manual](01_audio/03_microphone_manual.ipynb) — manual, local prerequisites required.
- [03 silero comparison manual](03_vad/03_silero_comparison_manual.ipynb) — manual, local prerequisites required.
- [03 model device matrix manual](04_stt/03_model_device_matrix_manual.ipynb) — manual, local prerequisites required.
- [04 multilingual noise manual](04_stt/04_multilingual_noise_manual.ipynb) — manual, local prerequisites required.
- [03 qwen3 inference manual](05_tts/03_qwen3_inference_manual.ipynb) — manual, local prerequisites required.
- [04 moss backend comparison manual](05_tts/04_moss_backend_comparison_manual.ipynb) — manual, local prerequisites required.
- [01 llamacpp manual](08_intent/01_llamacpp_manual.ipynb) — manual, local prerequisites required.

## Signal processing, evaluation and system experiments

- [Mel filter banks and MFCC](02_dsp/03_mel_mfcc.ipynb) — synthetic CI experiment
- [Butterworth filter design](02_dsp/04_filter_design.ipynb) — synthetic CI experiment
- [Automatic gain control](02_dsp/05_agc.ipynb) — synthetic CI experiment
- [Spectral gating](02_dsp/06_spectral_gating.ipynb) — synthetic CI experiment
- [VAD threshold ROC and precision recall](03_vad/04_threshold_roc.ipynb) — synthetic CI experiment
- [Streaming hypothesis commitment](04_stt/05_streaming_commit.ipynb) — synthetic CI experiment
- [Whisper silence and noise hallucinations](04_stt/06_silence_hallucination_manual.ipynb) — manual model experiment
- [Transform codec reconstruction baseline](05_tts/05_codec_reconstruction.ipynb) — synthetic CI experiment
- [Intent and slot validation](08_intent/02_slot_validation.ipynb) — synthetic CI experiment
- [Dialog fault injection](09_dialog/02_fault_injection.ipynb) — synthetic CI experiment
- [Queue backpressure](07_streaming/03_queue_backpressure.ipynb) — synthetic CI experiment
- [Speaker embedding decision thresholds](10_speaker/01_embedding_threshold.ipynb) — synthetic CI experiment
- [Fine-tuning manifest audit](11_finetuning/01_dataset_audit.ipynb) — synthetic CI experiment

## Advanced models and end-to-end systems

- [Reference-conditioned Qwen3-TTS](05_tts/06_voice_conditioning_manual.ipynb) — manual / local prerequisites
- [Neural codec reconstruction](05_tts/07_encodec_reconstruction_manual.ipynb) — manual / local prerequisites
- [Real speaker embedding comparison](10_speaker/02_ecapa_manual.ipynb) — manual / local prerequisites
- [TTS intelligibility proxy](06_evaluation/03_pronunciation_manual.ipynb) — manual / local prerequisites
- [Checkpoint evaluation](11_finetuning/02_checkpoint_evaluation_manual.ipynb) — manual / local prerequisites
- [German MOSS SFT preflight](11_finetuning/03_german_sft_plan_manual.ipynb) — manual / local prerequisites
- [Rolling-window Whisper experiment](04_stt/07_rolling_asr_manual.ipynb) — manual / local prerequisites
- [Constrained decoding with llama.cpp](08_intent/03_constrained_decoding_manual.ipynb) — manual / local prerequisites
- [Barge-in state simulation](09_dialog/03_barge_in.ipynb) — synthetic CI
- [Packet loss concealment baseline](07_streaming/04_packet_concealment.ipynb) — synthetic CI
- [End-to-end dialog orchestration](12_system_tests/01_dialog_pipeline.ipynb) — synthetic CI
- [Speech regression report](12_system_tests/02_regression_report.ipynb) — synthetic CI
- [Acoustic loopback measurement](12_system_tests/03_acoustic_loopback_manual.ipynb) — manual / local prerequisites
