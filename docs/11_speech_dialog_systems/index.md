# Speech Dialog Systems

## Engineering notes

Separate listening, endpointing, recognition, interpretation, synthesis and playback. Model turn state explicitly; cancellation and barge-in must invalidate stale responses.

## Practical investigation

Simulate consecutive turns, interruption during playback, timeout and empty recognition.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Local dialog runtime architecture](runtime_architecture.md)

## Architecture and fundamentals

- [Cascaded and native speech-to-speech systems](speech_to_speech.md)
