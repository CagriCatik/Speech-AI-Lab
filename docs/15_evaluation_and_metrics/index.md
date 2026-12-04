# Evaluation and Metrics

## Engineering notes

WER = (substitutions + deletions + insertions) / reference words. CER operates on characters. RTF is processing time divided by audio duration; below one indicates faster-than-real-time processing for that workload. Define text normalisation and empty-reference policy.

## Practical investigation

Publish per-language WER, CER, latency percentiles and resource use with configuration metadata.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Speech benchmark protocol](speech_benchmarks.md)

- [Audio quality assessment](audio_quality_assessment.md)
