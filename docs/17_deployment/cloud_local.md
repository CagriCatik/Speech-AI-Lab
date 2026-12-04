# Local and cloud speech deployment

Local inference reduces dependency on network connectivity and can keep audio within a controlled system; it still requires model provisioning, security updates, hardware and resource management. Cloud APIs can provide managed scaling and capabilities but add network latency, service limits, cost, data processing and availability considerations.

Define a provider-independent contract for ASR, TTS and semantic inference. Keep authentication, retry policy and transport details within adapters. Do not retry non-idempotent external actions automatically. Bound retries and distinguish connection failure, quota rejection, timeout and invalid input.

For privacy-sensitive deployments, document where audio, transcript, diagnostics and model inputs are processed and retained. Do not silently fall back from local to cloud: require an explicit policy and user authorization where needed.

Compare measured end-to-end latency, availability, per-request cost, concurrency, language support and operational effort. Avoid hard-coded pricing or model availability in durable notes; link current provider documentation and record the date of evaluation.

Suggested experiment: run an identical consented or synthetic utterance corpus across selected local and cloud providers, with network conditions and settings recorded. No cloud comparison has been executed in this repository.

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
