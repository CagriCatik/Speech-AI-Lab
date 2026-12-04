# Local runtime configuration

Keep model paths, providers, devices, timeouts and thresholds in validated configuration. Secrets belong to environment variables or secret storage, never committed YAML. Resolve paths relative to a documented base and preserve paths containing spaces.

Provide separate dependency groups for docs, CPU inference, GPU inference and optional UI. Avoid loading all backends during import. Runtime composition checks selected providers and returns clear startup errors. Model downloads are explicit setup steps.

A local CLI and optional desktop dashboard should share the same application service. The UI displays state, audio levels, transcript and timing but must not own the audio or inference pipeline. Run blocking inference outside the UI thread.

Record platform, Python version, runtime and model revisions for reproducibility. Test shutdown, missing checkpoints, unsupported precision and offline operation.

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
