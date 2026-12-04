# Reference project registry

## MOSS-TTS-NANO

[Repository](https://github.com/CagriCatik/MOSS-TTS-NANO) — experimental local TTS adaptation with PyTorch/ONNX inference, data preparation, German SFT, export and FastAPI.

Knowledge-base links:

- [Model case study](../06_text_to_speech/moss_nano.md)
- [Fine-tuning](../06_text_to_speech/codec_finetuning.md)
- [ASR-assisted preparation](../05_speech_to_text/dataset_transcription.md)
- [ONNX export](../13_model_optimization/onnx_export.md)
- [Service architecture](../17_deployment/tts_service.md)

Keep the reference implementation external rather than duplicating its model-specific code. This repository owns portable engineering concepts and small independent exercises. External repository documentation is evidence of documented interfaces, not proof that every path has passed integration tests.
