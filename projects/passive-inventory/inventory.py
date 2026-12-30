"""Offline illustration using synthetic observations only."""
from ipaddress import IPv4Address

KNOWN = {"192.0.2.10", "192.0.2.20", "192.0.2.30"}
FLOWS = [
    ("192.0.2.20", "192.0.2.10", 102),
    ("192.0.2.30", "192.0.2.10", 102),
    ("192.0.2.99", "192.0.2.10", 102),
]


def unknown_sources(flows, known):
    """Report each unlisted source contacting an inventoried destination once."""
    inventory = {IPv4Address(ip) for ip in known}
    observed = {IPv4Address(src) for src, dst, _ in flows if IPv4Address(dst) in inventory}
    return [str(ip) for ip in sorted(observed - inventory)]


if __name__ == "__main__":
    for address in unknown_sources(FLOWS, KNOWN):
        print(f"Review unknown source {address}")
