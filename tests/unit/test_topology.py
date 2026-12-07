import pytest

from splayx.topology import Host, Link, Switch, SwitchRole, Topology


@pytest.fixture
def basic_topology():
    nodes = [
        Host("host-1"),
        Switch("leaf-1", SwitchRole.LEAF),
        Switch("spine-1", SwitchRole.SPINE),
    ]

    links = [
        Link("link-1", "host-1", "leaf-1", 10_000_000_000, 1_000_000),
        Link("link-2", "leaf-1", "host-1", 10_000_000_000, 1_000_000),
        Link("link-3", "leaf-1", "spine-1", 40_000_000_000, 2_000_000),
        Link("link-4", "spine-1", "leaf-1", 40_000_000_000, 2_000_000),
    ]

    return Topology(nodes, links)


def test_topology_contains_nodes_and_links(basic_topology):
    assert len(basic_topology) == 3
    assert len(basic_topology.links) == 4


def test_get_node(basic_topology):
    assert basic_topology.get_node("host-1") == Host("host-1")


def test_outgoing_links(basic_topology):
    links = basic_topology.outgoing_links("leaf-1")

    assert {link.id for link in links} == {"link-2", "link-3"}


def test_incoming_links(basic_topology):
    links = basic_topology.incoming_links("leaf-1")

    assert {link.id for link in links} == {"link-1", "link-4"}


def test_duplicate_node_id_is_rejected():
    with pytest.raises(ValueError, match="Duplicate node id"):
        Topology(
            [Host("host-1"), Switch("host-1", SwitchRole.LEAF)],
            [],
        )


def test_unknown_link_endpoint_is_rejected():
    with pytest.raises(ValueError, match="unknown target"):
        Topology(
            [Host("host-1")],
            [Link("link-1", "host-1", "missing", 1_000_000, 1000)],
        )


def test_duplicate_link_id_is_rejected():
    link = Link("link-1", "host-1", "leaf-1", 1_000_000, 1000)

    with pytest.raises(ValueError, match="Duplicate link id"):
        Topology(
            [Host("host-1"), Switch("leaf-1", SwitchRole.LEAF)],
            [link, link],
        )


def test_invalid_bandwidth_is_rejected():
    with pytest.raises(ValueError, match="bandwidth"):
        Link("link-1", "a", "b", 0, 1000)


def test_negative_buffer_is_rejected():
    with pytest.raises(ValueError, match="buffer"):
        Link("link-1", "a", "b", 1_000_000, -1)


def test_topology_is_read_only(basic_topology):
    with pytest.raises(TypeError):
        basic_topology.nodes["new-host"] = Host("new-host")
