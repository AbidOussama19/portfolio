import unittest
from inventory import FLOWS, KNOWN, unknown_sources


class InventoryTests(unittest.TestCase):
    def test_repeated_observations(self):
        self.assertEqual(unknown_sources(FLOWS * 2, KNOWN), ["192.0.2.99"])

    def test_known_only(self):
        self.assertEqual(unknown_sources(FLOWS[:2], KNOWN), [])

    def test_out_of_scope_destination(self):
        self.assertEqual(unknown_sources([("192.0.2.99", "192.0.2.98", 102)], KNOWN), [])

    def test_invalid_source(self):
        with self.assertRaises(ValueError):
            unknown_sources([("invalid", "192.0.2.10", 102)], KNOWN)
