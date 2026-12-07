import pytest

from splayx.topology.models import Link, Node


def test_create_node() -> None:
    node = Node(id="A")

    assert node.id == "A"


def test_node_requires_non_empty_id() -> None:
    with pytest.raises(ValueError):
        Node(id="")


def test_create_link() -> None:
    link = Link(
        node_a="A",
        node_b="B",
        bandwidth=10e9,
        buffer=1_000_000,
        delay=0.001,
    )

    assert link.node_a == "A"
    assert link.node_b == "B"
    assert link.bandwidth == 10e9


def test_link_cannot_connect_node_to_itself() -> None:
    with pytest.raises(ValueError):
        Link("A", "A", 10e9, 1_000_000)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"bandwidth": 0},
        {"bandwidth": -1},
        {"bandwidth": float("inf")},
        {"bandwidth": float("nan")},
        {"buffer": -1},
        {"delay": -1},
        {"delay": float("nan")},
    ],
)
def test_link_validation(kwargs: dict[str, float | int]) -> None:
    params = {
        "node_a": "A",
        "node_b": "B",
        "bandwidth": 10e9,
        "buffer": 1_000_000,
        "delay": 0.001,
    }
    params.update(kwargs)

    with pytest.raises(ValueError):
        Link(**params)
