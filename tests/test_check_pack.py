import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from check_pack import check  # noqa: E402

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "sample",
                      "evidence-index.csv")


class CheckPackTest(unittest.TestCase):
    def test_sample_complete_for_product_not_received(self):
        r = check(SAMPLE, "product_not_received")
        self.assertTrue(r["complete"])
        self.assertEqual(r["exhibits"], 5)

    def test_missing_refund_record_flagged(self):
        r = check(SAMPLE, "credit_not_processed")
        self.assertFalse(r["complete"])
        self.assertEqual(r["missing"], ["refund_record"])

    def test_days_left(self):
        r = check(SAMPLE, "duplicate", "2026-12-31",
                  today=datetime.date(2026, 12, 12))
        self.assertEqual(r["days_left"], 19)


if __name__ == "__main__":
    unittest.main()
