import unittest
from analysis import load,stats

class TestStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.samples,cls.ranges=load()
        cls.result=stats(cls.samples,cls.ranges)
    def test_counts(self):
        self.assertEqual((self.result['sample_count'],self.result['unit_count'],self.result['range_count']),(11,6,33))
        self.assertEqual(self.result['material_counts'],{'charcoal':8,'vegetable fiber':3})
        self.assertEqual(self.result['zone_counts'],{'north':4,'south':7})
    def test_open_ends(self):
        self.assertEqual(sum(r['end_ce'] is None for r in self.ranges),6)
        self.assertTrue(all(r['end_label']=='post-1950' for r in self.ranges if r['end_ce'] is None))
    def test_rounding(self):
        self.assertEqual(sorted(self.result['published_probability_sums_pct'].values()),[95.4]*10+[95.5])
    def test_pairs(self):
        self.assertEqual([p['any_reported_interval_overlap'] for p in self.result['paired_material_checks']],[False,False,True])
        self.assertEqual([p['identical_reported_ranges'] for p in self.result['paired_material_checks']],[False,False,True])
    def test_conventional_values_preserved(self):
        self.assertEqual(next(s['ageBP'] for s in self.samples if s['lab']=='Beta-642313'),270)
        self.assertEqual(next(s['ageBP'] for s in self.samples if s['lab']=='Beta-642314'),330)
        self.assertEqual(next(s['material'] for s in self.samples if s['lab']=='Beta-657601'),'charcoal')

if __name__=='__main__':unittest.main()
