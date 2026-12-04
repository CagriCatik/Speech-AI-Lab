# Acoustic echo cancellation

A microphone signal may contain near-end speech, noise and a filtered version of far-end playback. In a linear approximation:

~~~text
d[n] = s[n] + v[n] + (h * x)[n]
e[n] = d[n] - (h_hat * x)[n]
~~~

The playback reference x must correspond to the signal sent to the speaker. An adaptive filter estimates the acoustic path h. Delay alignment, clock drift, nonlinear loudspeaker distortion and room changes complicate cancellation.

For normalized least mean squares, an illustrative update is w_next = w + mu e x_vec / (epsilon + ||x_vec||²). Control adaptation during double-talk so near-end speech is not treated as an echo-path error. Practical AEC often adds residual echo suppression and nonlinear handling.

Distinguish AEC from noise suppression and automatic gain control. In a sequential test harness, muting capture during playback and applying a guard interval avoids some echo but is not full-duplex AEC. Barge-in requires reliable detection while playback continues.

Measure echo return loss enhancement during far-end-only intervals, and near-end distortion during double-talk. Test changing playback volume, delay, room response and device clock mismatch.

Reference: [WebRTC Audio Processing module](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
