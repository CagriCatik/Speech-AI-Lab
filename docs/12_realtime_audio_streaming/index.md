# Real-time Audio Streaming

## Engineering notes

Bound queues and define overflow policy. Use monotonic timestamps and keep audio callbacks free of blocking inference. Distinguish chunk size from algorithmic latency.

## Practical investigation

Stress producer-consumer imbalance, dropped frames and reconnects.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Audio streaming and latency](latency_and_buffers.md)

## Architecture and fundamentals

- [RTP, SIP, WebRTC and VoIP](voip_protocols.md)
