import unittest
from analysis import audit, read_rows

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.phases=read_rows("phase_counts.csv")
        self.categories=read_rows("category_counts.csv")
    def test_reconciliation(self):
        a=audit(self.phases,self.categories)
        self.assertEqual(a["program_total"],39)
        self.assertEqual(a["phases"]["1"]["unallocated_in_public_summary"],0)
        self.assertEqual(a["phases"]["2"]["unallocated_in_public_summary"],7)
        self.assertEqual(a["category_listed_total"],32)
        self.assertEqual(a["phase_1_reference_difference"],2)
        self.assertTrue(a["rcu_total_agrees"])
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.phases,self.categories+[self.categories[0]])
    def test_overcount_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.phases,self.categories+[{"phase":"2","category":"extra","count":"8"}])
    def test_inconsistent_phase_total_rejected(self):
        self.phases[0]["count"]="40"
        with self.assertRaises(ValueError):
            audit(self.phases,self.categories)
