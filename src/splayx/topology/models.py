"""Core topology data models."""

from dataclasses import dataclass
from enum import StrEnum
from math import isfinite
from typing import TypeAlias


@dataclass(frozen=True, slots=True)
class Host:
    """An endpoint, generates or receives traffic."""

    id: str

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("Host id must not be empty")


class SwitchRole(StrEnum):
    """Supported switch roles."""

    LEAF = "leaf"
    SPINE = "spine"
    BORDER = "border"


@dataclass(frozen=True, slots=True)
class Switch:
    """A forwarding engine."""

    id: str
    role: SwitchRole

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("Switch id must not be empty")


Node: TypeAlias = Host | Switch


@dataclass(frozen=True, slots=True)
class Link:
    """A directed network link with an egress buffer."""

    id: str
    src: str
    dst: str
    bandwidth: float  # bit per second
    buffer: int  # bytes
    delay: float = 0.0  # seconds

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("Link id must not be empty")

        if not self.src or not self.src:
            raise ValueError("Link source and destination must not be empty")

        if self.src == self.dst:
            raise ValueError("Self-links are not supported")

        if not isfinite(self.bandwidth) or self.bandwidth <= 0:
            raise ValueError("Link bandwidth must be a positive finite number")

        if self.buffer < 0:
            raise ValueError("Link buffer capacity must not be negative")

        if not isfinite(self.delay) or self.delay < 0:
            raise ValueError("Propagation delay must be finite and non-negative")
