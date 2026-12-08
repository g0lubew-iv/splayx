"""Binary trie for IPv4 prefix lookup."""

from __future__ import annotations

from dataclasses import dataclass

from splayx.topology.models import Link


@dataclass(slots=True)
class _TrieNode:
    zero: _TrieNode | None = None
    one: _TrieNode | None = None
    links: tuple[Link, ...] | None = None


class Trie:
    """Binary trie supporting longest prefix match for IPv4."""

    __slots__ = ("_root",)

    def __init__(self) -> None:
        self._root = _TrieNode()

    def insert(
        self, network_address: int, prefix_length: int, links: tuple[Link, ...]
    ) -> None:
        """Insert links for an IPv4 network prefix."""
        node = self._root

        for bit_position in range(31, 31 - prefix_length, -1):
            bit = (network_address >> bit_position) & 1

            if bit == 0:
                if node.zero is None:
                    node.zero = _TrieNode()
                node = node.zero
            else:
                if node.one is None:
                    node.one = _TrieNode()
                node = node.one

        if node.links is None:
            node.links = links
            return

        existing_ids = {id(link) for link in node.links}
        additions = tuple(link for link in links if id(link) not in existing_ids)
        node.links += additions

    def lookup(self, address: int) -> tuple[Link, ...] | None:
        """Return links for the longest matching prefix."""
        node = self._root
        best_match = node.links

        for bit_position in range(31, -1, -1):
            bit = (address >> bit_position) & 1
            node = node.one if bit else node.zero

            if node is None:
                break

            if node.links is not None:
                best_match = node.links

        return best_match
