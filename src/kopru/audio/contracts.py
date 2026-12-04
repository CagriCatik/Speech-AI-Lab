from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class AudioFormat:
    sample_rate: int = 16000
    channels: int = 1

    def __post_init__(self) -> None:
        if self.sample_rate <= 0 or self.channels <= 0:
            raise ValueError("Invalid audio format")

@dataclass(frozen=True)
class AudioChunk:
    samples: tuple[float, ...]
    format: AudioFormat = AudioFormat()

    def __post_init__(self) -> None:
        if len(self.samples) % self.format.channels:
            raise ValueError("Incomplete audio frame")
        if any(not isfinite(x) or abs(x) > 1 for x in self.samples):
            raise ValueError("Expected finite normalized PCM")

    @property
    def duration(self) -> float:
        return len(self.samples) / self.format.channels / self.format.sample_rate

