import unittest
from rcpt_parse.mod import extract_total
class T(unittest.TestCase):
    def test_t(self): self.assertEqual(extract_total("Subtotal 10.00\nTOTAL: 12.50"), 12.5)
