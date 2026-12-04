# Audio Preprocessing

## Engineering notes

Resampling needs anti-alias filtering when reducing sample rate. Normalisation changes gain, not signal-to-noise ratio. Acoustic echo cancellation requires a playback reference and timing alignment.

## Practical investigation

Test clipping, silence, stereo downmix and mismatched sample rates.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Capture and preprocessing](capture_pipeline.md)

## Architecture and fundamentals

- [Acoustic echo cancellation](acoustic_echo.md)
