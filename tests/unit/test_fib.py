"""Tests for the IPv4 forwarding information base."""

import pytest

from splayx.forwarding import FIB
from splayx.topology.models import Link


@pytest.fixture
def links() -> tuple[Link, Link, Link]:
    return (
        Link("A", "B", bandwidth=10e9, buffer=100_000),
        Link("A", "C", bandwidth=10e9, buffer=100_000),
        Link("A", "D", bandwidth=10e9, buffer=100_000),
    )


def test_single_route(links: tuple[Link, ...]) -> None:
    fib = FIB()
    fib.add_route("10.0.0.0/8", links[0])

    assert fib.lookup("10.1.2.3") == (links[0],)


def test_longest_prefix_match(links: tuple[Link, ...]) -> None:
    fib = FIB()
    fib.add_route("10.0.0.0/8", links[0])
    fib.add_route("10.1.0.0/16", links[1])
    fib.add_route("10.1.2.0/24", links[2])

    assert fib.lookup("10.1.2.3") == (links[2],)
    assert fib.lookup("10.1.3.3") == (links[1],)
    assert fib.lookup("10.2.3.4") == (links[0],)


def test_no_matching_route() -> None:
    fib = FIB()

    assert fib.lookup("192.168.1.1") is None


def test_default_route(links: tuple[Link, ...]) -> None:
    fib = FIB()
    fib.add_route("0.0.0.0/0", links[0])

    assert fib.lookup("192.168.1.1") == (links[0],)
    assert fib.lookup("8.8.8.8") == (links[0],)


def test_default_route_with_more_specific_route(
    links: tuple[Link, ...],
) -> None:
    fib = FIB()
    fib.add_route("0.0.0.0/0", links[0])
    fib.add_route("10.0.0.0/8", links[1])

    assert fib.lookup("10.1.2.3") == (links[1],)
    assert fib.lookup("192.168.1.1") == (links[0],)


def test_multiple_links_for_same_prefix(
    links: tuple[Link, ...],
) -> None:
    fib = FIB()
    fib.add_route("10.1.0.0/16", (links[0], links[1]))

    assert fib.lookup("10.1.2.3") == (links[0], links[1])


def test_repeated_prefix_adds_links(
    links: tuple[Link, ...],
) -> None:
    fib = FIB()
    fib.add_route("10.1.0.0/16", links[0])
    fib.add_route("10.1.0.0/16", links[1])

    assert fib.lookup("10.1.2.3") == (links[0], links[1])


def test_empty_route_is_rejected() -> None:
    fib = FIB()

    with pytest.raises(ValueError):
        fib.add_route("10.0.0.0/8", ())


def test_ipv6_network_is_rejected(links: tuple[Link, ...]) -> None:
    fib = FIB()

    with pytest.raises(ValueError):
        fib.add_route("::/0", links[0])


def test_ipv6_address_is_rejected(links: tuple[Link, ...]) -> None:
    fib = FIB()
    fib.add_route("10.0.0.0/8", links[0])

    with pytest.raises(ValueError):
        fib.lookup("2001:db8::1")
