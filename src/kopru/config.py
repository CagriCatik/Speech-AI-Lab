from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

from kopru.domain.models import Agent, DomainPack


class AgentConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1)
    url: str = Field(min_length=1)
    skills: list[str] = Field(min_length=1)

class PackConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1)
    language: Literal["de", "en", "tr"]
    agents: list[AgentConfig] = Field(min_length=1)
    trusted_servers: list[str] = Field(default_factory=list)
    vocabulary: list[str] = Field(default_factory=list)

def load_pack(path: Path) -> DomainPack:
    cfg = PackConfig.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))
    if len({a.name for a in cfg.agents}) != len(cfg.agents):
        raise ValueError("Duplicate agent name")
    return DomainPack(cfg.name, cfg.language,
                      tuple(Agent(a.name, a.url, tuple(a.skills)) for a in cfg.agents),
                      frozenset(cfg.trusted_servers), tuple(cfg.vocabulary))

