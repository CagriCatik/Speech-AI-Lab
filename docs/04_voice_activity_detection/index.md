# Voice Activity Detection

## Engineering notes

Energy-based VAD is a useful baseline; neural VAD can improve robustness to noise. Endpointing adds onset confirmation, hangover and pre-roll independently of frame classification.

## Practical investigation

Compare RMS and Silero VAD using labelled speech intervals, false alarms, missed speech and endpoint delay.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [RMS, Silero and endpointing](endpointing.md)

## Architecture and fundamentals

- [Adaptive VAD calibration](adaptive_calibration.md)
