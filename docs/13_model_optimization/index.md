# Model Optimization

## Engineering notes

Quantisation, batching and backend selection affect memory, latency and potentially quality. Compare matched model revisions and workloads rather than assuming reduced precision improves every metric.

## Practical investigation

Measure cold and warm runs with fixed decoding parameters.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Additional studies

- [ONNX export and validation](onnx_export.md)
