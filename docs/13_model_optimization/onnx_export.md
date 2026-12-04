# ONNX export and validation

ONNX is a graph interchange format, not a guarantee of faster execution. Export compatibility depends on operators, shapes, opset, dynamic axes, external data and runtime providers. Autoregressive TTS may require several graphs plus a host-side generation loop and audio decoder.

Treat export as a reproducible build: pin source checkpoint, exporter revision, opset and runtime version. Check graph validity and load with the requested provider. Compare intermediate tensors when deterministic and compare end-to-end properties when sampling is stochastic.

Profile model loading, first generated chunk, decoding loop, codec synthesis, allocations and thread counts independently. Benchmark thread settings rather than assuming all cores improve performance. Record provider fallback and actual precision.

Never fix export incompatibilities by globally monkey-patching third-party runtime methods. Prefer explicit supported export paths or isolated adapters with regression tests.

References: [ONNX](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/), [MOSS export tooling](https://github.com/CagriCatik/MOSS-TTS-NANO/tree/main/onnx).
