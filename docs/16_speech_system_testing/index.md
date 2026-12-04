# Speech System Testing

## Engineering notes

Use deterministic fake adapters for orchestration tests and separate hardware-dependent integration tests. Compare transcripts with explicit normalisation rules and measure audio timing separately.

## Practical investigation

Test invalid audio, silence, model failure, device loss, duplicated events and cancellation.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Speech regression testing](regression_harness.md)
