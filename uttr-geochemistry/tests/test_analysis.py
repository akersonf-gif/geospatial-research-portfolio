import unittest
import numpy as np
from analysis import load,distances
class QA(unittest.TestCase):
    def test_table_total(self):
        s,a,n,mean,sd=load()
        self.assertEqual(n.sum(),203)
        self.assertEqual(mean.shape,(7,6))
        self.assertEqual(mean[2,1],181)
        self.assertEqual(sd[6,4],26)
    def test_pairwise(self):
        s,a,n,mean,sd=load()
        gap,d=distances(n,mean,sd)
        np.testing.assert_allclose(d,d.T)
        np.testing.assert_allclose(np.diag(d),0)
        pairs=np.triu_indices(7,1)
        self.assertAlmostEqual(d[2,6],min(d[pairs]))
        self.assertAlmostEqual(gap[2,6,4],1.76,places=2)
    def test_unknown(self):
        s,a,n,mean,sd=load()
        self.assertEqual(a[0]['CCS'],'')
        self.assertEqual(int(a[0]['remainder_unspecified']),15)
        self.assertEqual(int(a[1]['FGV']),0)
        self.assertEqual(int(a[1]['remainder_unspecified']),7)
        self.assertEqual(int(a[2]['CCS']),1)
