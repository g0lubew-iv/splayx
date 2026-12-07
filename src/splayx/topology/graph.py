"""Topology graph and structural validation."""

from collections.abc import Iterable, Mapping
from types import MappingProxyType

from splayx.topology.models import Link, Node


class Topology:
    """An immutable directed network topology."""

    __slots__ = ("_nodes", "_links", "_outgoing", "_incoming")

    def __init__(
        self,
        nodes: Iterable[Node],
        links: Iterable[Link],
    ) -> None:
        node_map: dict[str, Node] = {}

        for node in nodes:
            if node.id in node_map:
                raise ValueError(f"Duplicate node id: {node.id}")
            node_map[node.id] = node

        link_map: dict[str, Link] = {}
        outgoing: dict[str, list[Link]] = {node_id: [] for node_id in node_map}
        incoming: dict[str, list[Link]] = {node_id: [] for node_id in node_map}

        for link in links:
            if link.id in link_map:
                raise ValueError(f"Duplicate link id: {link.id}")

            if link.src not in node_map:
                raise ValueError(
                    f"Link '{link.id}' references unknown source node '{link.src}'"
                )

            if link.dst not in node_map:
                raise ValueError(
                    f"Link '{link.id}' references unknown target node '{link.dst}'"
                )

            link_map[link.id] = link
            outgoing[link.src].append(link)
            incoming[link.dst].append(link)

        self._nodes: Mapping[str, Node] = MappingProxyType(node_map)
        self._links: Mapping[str, Link] = MappingProxyType(link_map)

        self._outgoing = MappingProxyType(
            {key: tuple(value) for key, value in outgoing.items()}
        )
        self._incoming = MappingProxyType(
            {key: tuple(value) for key, value in incoming.items()}
        )

    @property
    def nodes(self) -> Mapping[str, Node]:
        return self._nodes

    @property
    def links(self) -> Mapping[str, Link]:
        return self._links

    def get_node(self, node_id: str) -> Node:
        try:
            return self._nodes[node_id]
        except KeyError:
            raise KeyError(f"Unknown node: {node_id}") from None

    def get_link(self, link_id: str) -> Link:
        try:
            return self._links[link_id]
        except KeyError:
            raise KeyError(f"Unknown link: {link_id}") from None

    def outgoing_links(self, node_id: str) -> tuple[Link, ...]:
        try:
            return self._outgoing[node_id]
        except KeyError:
            raise KeyError(f"Unknown node: {node_id}") from None

    def incoming_links(self, node_id: str) -> tuple[Link, ...]:
        try:
            return self._incoming[node_id]
        except KeyError:
            raise KeyError(f"Unknown node: {node_id}") from None

    def __len__(self) -> int:
        return len(self._nodes)

    def __repr__(self) -> str:
        return f"Topology(nodes={len(self._nodes)}, links={len(self._links)})"
