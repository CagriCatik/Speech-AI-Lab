# RTP, SIP, WebRTC and VoIP

## Protocol boundaries

VoIP describes voice communication over IP; it is not one protocol. SIP manages signalling and session lifecycle, SDP describes media parameters, RTP carries timestamped media and RTCP communicates reception and timing information. SRTP protects RTP media. WebRTC combines real-time media, secure transport, connectivity establishment and browser/native APIs; application signalling is not prescribed by WebRTC.

| Layer | Examples | Responsibility |
| --- | --- | --- |
| Signalling | SIP, application signalling | Session setup and negotiation |
| Session description | SDP | Media formats and transport parameters |
| Media | RTP, SRTP | Packetized audio |
| Control | RTCP | Reception statistics and synchronization |
| Connectivity | ICE, STUN, TURN | Candidate discovery and connectivity |
| Codec | Opus, G.711 | Audio representation |

RTP sequence numbers help detect loss and reordering; RTP timestamps are media-clock ticks, not wall-clock milliseconds. For a 48 kHz RTP clock and 20 ms packetization, timestamps advance by 960 per packet under normal continuous transmission. Codec clock conventions must be checked.

A jitter buffer trades delay against late-packet loss. Packet loss concealment generates substitute audio, not the original missing speech. Measure loss, reordering, jitter, playout delay and end-to-end conversational latency.

## Vehicle context

Bluetooth HFP can carry hands-free call audio using Bluetooth transports; it is not itself SIP/RTP. Cellular IMS voice uses IP multimedia signalling and media under operator profiles. Automotive Ethernet can carry IP-based audio services, but vehicle architecture determines the actual protocol stack. Diagnostic protocols such as UDS/DoIP are not voice media transports.

Standards: [RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550), [SIP RFC 3261](https://www.rfc-editor.org/rfc/rfc3261), [SDP RFC 8866](https://www.rfc-editor.org/rfc/rfc8866), [SRTP RFC 3711](https://www.rfc-editor.org/rfc/rfc3711), [Opus RTP RFC 7587](https://www.rfc-editor.org/rfc/rfc7587), [WebRTC W3C](https://www.w3.org/TR/webrtc/).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
