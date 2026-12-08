"""IPv4 forwarding information base."""

from ipaddress import IPv4Address, IPv4Network

from splayx.forwarding.trie import Trie
from splayx.topology.models import Link


class FIB:
    """IPv4 forwarding table with longest prefix match."""

    __slots__ = ("_trie",)

    def __init__(self) -> None:
        self._trie = Trie()

    def add_route(
        self,
        prefix: IPv4Network | str,
        links: Link | tuple[Link, ...] | list[Link],
    ) -> None:
        """Add one or more links for an IPv4 prefix."""
        network = IPv4Network(prefix) if isinstance(prefix, str) else prefix

        if not isinstance(network, IPv4Network):
            raise TypeError("FIB supports IPv4 networks only")

        if isinstance(links, Link):
            route_links = (links,)
        else:
            route_links = tuple(links)

        if not route_links:
            raise ValueError("A route must contain at least one link")

        if not all(isinstance(link, Link) for link in route_links):
            raise TypeError("All route entries must be Link instances")

        self._trie.insert(
            network_address=int(network.network_address),
            prefix_length=network.prefixlen,
            links=route_links,
        )

    def lookup(self, address: IPv4Address | str) -> tuple[Link, ...] | None:
        """Find links using longest prefix match."""
        ip = IPv4Address(address) if isinstance(address, str) else address

        if not isinstance(ip, IPv4Address):
            raise TypeError("FIB supports IPv4 addresses only")

        return self._trie.lookup(int(ip))
