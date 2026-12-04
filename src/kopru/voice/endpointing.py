from dataclasses import dataclass, field

from kopru.audio.contracts import AudioChunk


@dataclass
class EndpointDetector:
    threshold: float = .5
    onset_frames: int = 2
    trailing_frames: int = 16
    max_frames: int = 625
    pre_roll: int = 8
    buffer: list[AudioChunk] = field(default_factory=list)
    active: bool = False
    voiced: int = 0
    silence: int = 0

    def __post_init__(self) -> None:
        if not 0 < self.threshold <= 1 or min(self.onset_frames, self.trailing_frames) < 1:
            raise ValueError("Invalid endpointing settings")
        if self.pre_roll < 0 or self.max_frames <= max(self.pre_roll, self.onset_frames):
            raise ValueError("Invalid frame limits")

    def feed(self, frame: AudioChunk, probability: float) -> tuple[AudioChunk, ...] | None:
        if frame.format.sample_rate != 16000 or frame.format.channels != 1 or len(frame.samples) != 512:
            raise ValueError("Expected 512 mono samples at 16 kHz")
        if not 0 <= probability <= 1:
            raise ValueError("Invalid probability")
        self.buffer.append(frame)
        self.voiced = self.voiced + 1 if probability >= self.threshold else 0
        if not self.active:
            self.buffer = self.buffer[-max(self.pre_roll, self.onset_frames):]
            self.active = self.voiced >= self.onset_frames
            return None
        self.silence = 0 if probability >= self.threshold else self.silence + 1
        if self.silence >= self.trailing_frames or len(self.buffer) >= self.max_frames:
            result = tuple(self.buffer)
            self.reset()
            return result
        return None

    def reset(self) -> None:
        self.buffer.clear()
        self.active = False
        self.voiced = self.silence = 0

