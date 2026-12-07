"""Core topology data models."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True, slots=True)
class Node:
    """Network forwarding engine."""

    id: str

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("Node ID must not be empty")


@dataclass(frozen=True, slots=True)
class Link:
    """Full-duplex link between two network nodes."""

    node_a: str
    node_b: str
    bandwidth: float  # bit per second
    buffer: int  # bytes
    delay: float = 0.0  # seconds

    def __post_init__(self) -> None:
        if not self.node_a or not self.node_b:
            raise ValueError("Link endpoints must not be empty")

        if self.node_a == self.node_b:
            raise ValueError("A link cannot connect a node to itself")

        if not isfinite(self.bandwidth) or self.bandwidth <= 0:
            raise ValueError("Link bandwidth must be finite and positive")

        if self.buffer < 0:
            raise ValueError("Link buffer must not be negative")

        if not isfinite(self.delay) or self.delay < 0:
            raise ValueError("Link delay must be finite and non-negative")
