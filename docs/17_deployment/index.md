# Deployment

## Engineering notes

Separate model acquisition from runtime startup. Record model licences, revisions, checksums and hardware requirements. Avoid downloading large models in unit tests.

## Practical investigation

Verify offline startup, missing-model diagnostics and clean shutdown.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Local runtime configuration](local_runtime.md)

## Additional studies

- [Local TTS service architecture](tts_service.md)

## Architecture and fundamentals

- [Local and cloud speech deployment](cloud_local.md)
