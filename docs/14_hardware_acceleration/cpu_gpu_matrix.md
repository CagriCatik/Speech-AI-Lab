# CPU and GPU runtime comparison

Define a matrix of model revision, backend, execution provider, precision, thread count, batch size and input duration. Report unsupported combinations explicitly. CPU, CUDA and Apple Silicon must not be treated as interchangeable execution providers.

Measure wall-clock duration with a monotonic timer. Synchronise asynchronous accelerator work where the framework requires it. Separate model initialization, warm-up, steady-state inference and end-to-end latency. Record peak memory with the measurement method and scope; process RSS and accelerator allocator peaks measure different things.

Test short and long utterances, repeated calls and concurrent requests. Keep concurrency within explicit runtime limits. Avoid loading duplicate checkpoints merely to serve multiple HTTP requests.

The public MOSS adaptation provides CPU ONNX and PyTorch inference paths. A comparison is planned here; no measured performance values are claimed.
