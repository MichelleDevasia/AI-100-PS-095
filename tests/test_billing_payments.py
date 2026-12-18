"""Week 1 acceptance scenarios."""

import unittest


@unittest.skip("Design only. Enable with the corresponding engine implementation.")
class TestBillingPayments(unittest.TestCase):
    def test_gst_equal_threshold(self):
        """BR-07. Rs 7,500 maintenance and Rs 2,000,001 collections yield zero GST."""
        self.fail("Pending implementation")

    def test_interest_boundary(self):
        """BR-08. Payment at 23:59 on day 15 incurs zero days. Day 16 incurs one."""
        self.fail("Pending implementation")

    def test_partial_payment(self):
        """BR-09. A partial receipt leaving exactly two overdue months cannot reset to NORMAL."""
        self.fail("Pending implementation")
