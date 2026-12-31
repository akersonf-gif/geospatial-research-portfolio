import unittest
from evaluate import generate, metrics, threshold_metrics, review_policy, qa_flags

class TestWorkflow(unittest.TestCase):
    def setUp(self): self.samples,self.records=generate()
    def test_repeatability(self): self.assertEqual((self.samples,self.records),generate())
    def test_confusion_accounting(self):
        m=threshold_metrics(self.samples,.5)
        self.assertEqual(m["tp"]+m["tn"]+m["fp"]+m["fn"],len(self.samples))
        self.assertEqual(m["tp"]+m["fn"],sum(s["reference_label"] for s in self.samples))
    def test_threshold_monotonicity(self):
        self.assertGreaterEqual(threshold_metrics(self.samples,.2)["recall"],threshold_metrics(self.samples,.8)["recall"])
    def test_review_policy(self):
        m=review_policy(self.samples,.35,.65)
        self.assertEqual(m["review_count"],sum(.35<=s["confidence"]<.65 for s in self.samples))
        self.assertLessEqual(m["fn"],threshold_metrics(self.samples,.5)["fn"])
        self.assertLessEqual(m["fp"],threshold_metrics(self.samples,.5)["fp"])
    def test_qa(self):
        f=qa_flags(self.samples,self.records)
        self.assertEqual(len(f),8)
        self.assertEqual(len({x["row"] for x in f}),8)
        self.assertEqual(sum(x["issue"]=="DUPLICATE_RECORD_ID" for x in f),2)
        self.assertTrue(all(x["release_status"]=="hold" for x in f))
    def test_clean(self):
        self.assertEqual(qa_flags(self.samples,self.records[:4]),[])
if __name__=="__main__":unittest.main(verbosity=2)
