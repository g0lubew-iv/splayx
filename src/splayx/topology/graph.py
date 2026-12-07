"""Topology graph representation."""

from collections.abc import Iterable, Mapping
from types import MappingProxyType

from splayx.topology.models import Link, Node


class Topology:
    """An immutable undirected network multigraph."""

    __slots__ = ("_nodes", "_links", "_adjacency")

    def __init__(self, nodes: Iterable[Node], links: Iterable[Link]) -> None:
        node_map: dict[str, Node] = {}

        for node in nodes:
            if node.id in node_map:
                raise ValueError(f"Duplicate node ID: {node.id}")

            node_map[node.id] = node

        adjacency = {node_id: [] for node_id in node_map}
        link_list = []

        for link in links:
            if link.node_a not in node_map:
                raise ValueError(f"Link references unknown node: {link.node_a}")

            if link.node_b not in node_map:
                raise ValueError(f"Link references unknown node: {link.node_b}")

            link_list.append(link)
            adjacency[link.node_a].append(link)
            adjacency[link.node_b].append(link)

        self._nodes: Mapping[str, Node] = MappingProxyType(node_map)
        self._links: tuple[Link, ...] = tuple(link_list)
        self._adjacency: Mapping[str, tuple[Link, ...]] = MappingProxyType(
            {node_id: tuple(node_links) for node_id, node_links in adjacency.items()}
        )

    @property
    def nodes(self) -> Mapping[str, Node]:
        """Return all nodes indexed by their IDs."""
        return self._nodes

    @property
    def links(self) -> tuple[Link, ...]:
        """Return all physical links."""
        return self._links

    @property
    def adjacency(self) -> Mapping[str, tuple[Link, ...]]:
        """Return the adjacency list indexed by node IDs."""
        return self._adjacency

    def get_node(self, node_id: str) -> Node:
        """Return a node by its ID."""
        try:
            return self._nodes[node_id]
        except KeyError:
            raise KeyError(f"Unknown node: {node_id}") from None

    def get_adjacent_links(self, node_id: str) -> tuple[Link, ...]:
        """Return all links connected to a node."""
        try:
            return self._adjacency[node_id]
        except KeyError:
            raise KeyError(f"Unknown node: {node_id}") from None

    def get_neighbors(self, node_id: str) -> tuple[Node, ...]:
        """Return unique neighboring nodes."""
        adjacent_links = self.get_adjacent_links(node_id)

        neighbor_ids = dict.fromkeys(
            link.node_b if link.node_a == node_id else link.node_a
            for link in adjacent_links
        )

        return tuple(self._nodes[neighbor_id] for neighbor_id in neighbor_ids)

    def __len__(self) -> int:
        """Return the number of nodes."""
        return len(self._nodes)

    def __repr__(self) -> str:
        return f"Topology(nodes={len(self._nodes)}, links={len(self._links)})"
