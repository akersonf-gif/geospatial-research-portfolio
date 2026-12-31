import unittest
from analysis import load,summarize
class TestAudit(unittest.TestCase):
    def test_counts(self):
        m,e=load()
        self.assertEqual(m['New sites'],60)
        self.assertEqual(m['Previously known sites'],2)
        self.assertEqual(m['Recorded features'],264)
        self.assertEqual(m['Confirmed Paleolithic tools'],6)
    def test_evidence(self):
        m,e=load()
        self.assertEqual(e[0]['explicit_minimum'],'2')
        self.assertEqual(e[1]['certainty'],'Suggestive')
        self.assertEqual(e[2]['explicit_minimum'],'')
        self.assertEqual(e[3]['certainty'],'Unresolved')
    def test_rates(self):
        m,e=load();s=summarize(m)
        self.assertEqual(s['higher_significance_sites'],22)
        self.assertEqual(s['considerable_pct'],27.3)
        self.assertEqual(s['some_pct'],72.7)
        self.assertEqual(s['new_sites_per_km2'],21.05)
        self.assertEqual(s['features_per_km2'],92.63)
