"""Week 1 acceptance scenarios."""

import unittest


@unittest.skip("Design only. Enable with the corresponding engine implementation.")
class TestSettlementReporting(unittest.TestCase):
    def test_advance_rate_change(self):
        """BR-10. Rs 40,740 covers 12 months at Rs 3,500 despite a month 4 rise."""
        self.fail("Pending implementation")

    def test_transfer_before_certificate(self):
        """BR-11. Dues pass on June 10. A June 11 certificate cannot reverse the transfer."""
        self.fail("Pending implementation")
