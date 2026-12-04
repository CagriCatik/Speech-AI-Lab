# MOSS-TTS-Nano case study

## Scope and provenance

The [public experimental adaptation](https://github.com/CagriCatik/MOSS-TTS-NANO) documents both PyTorch and ONNX inference, German fine-tuning, batch synthesis and a web service. Its README describes the upstream model as an approximately 100-million-parameter autoregressive TTS system with 48 kHz stereo output. These are repository-reported characteristics, not independently measured results.

## Runtime boundaries

The application should own request validation and result formatting; the runtime manager owns model selection, lifecycle and resource ownership. The model adapter implements synthesis and, where supported, incremental synthesis. Keep HTTP handling out of the model runtime. The public adaptation exposes runtime and manager protocols in server/runtime.py; these are structural seams rather than proof of backend interchangeability.

## Reproduction

Follow the linked repository's installation and model acquisition instructions. Run from its root:

~~~bash
python infer.py --checkpoint OpenMOSS-Team/MOSS-TTS-Nano --mode continuation --device cpu --text "Guten Morgen." --output-audio-path generated_audio/torch.wav
python infer_onnx.py --execution-provider cpu --cpu-threads 4 --text "Guten Morgen." --output-audio-path generated_audio/onnx.wav
~~~

These commands are transcribed from the documented interface; they have not been executed in this knowledge-base repository. Compare output duration, sample format, intelligibility, latency and resource consumption. Do not expect bitwise equivalence between stochastic generation backends.

Sources: [adaptation README](https://github.com/CagriCatik/MOSS-TTS-NANO), [upstream](https://github.com/OpenMOSS/MOSS-TTS-Nano), [model card](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano).
