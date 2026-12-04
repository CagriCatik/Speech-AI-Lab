# Audio contracts and device selection

An audio clip must carry sample rate, channel count, sample representation and frame count. A frame contains one sample per channel. Duration is frames / sample rate; byte length for interleaved PCM is frames × channels × bytes per sample.

Use float32 in [-1, 1] for processing and explicit PCM16 conversion for WAV interchange. Saturate before converting; never reinterpret integer bytes as float samples. Check finite values, shape and nonzero sample rate at the adapter boundary.

For local playback and recording, enumerate input and output devices separately. Resolve a configured name against host API and capabilities; reject ambiguous matches rather than silently selecting the default. Device indices can change after reboot. Verify supported sample rate and channels before opening a stream. Keep capture and playback formats independent and resample explicitly at the model boundary.

Debug recordings should preserve original capture and processed audio separately, with unique interaction IDs and timestamps. Do not write files from the audio callback.

### Acceptance checks

- A one-second mono clip at 16 kHz has 16,000 frames.
- Stereo downmix preserves duration.
- Missing devices and unsupported formats yield actionable errors.
- Empty clips, NaN and clipping are detected.

Reference: [python-sounddevice](https://python-sounddevice.readthedocs.io/).

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
