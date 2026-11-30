import unittest
from arena import public_only, render, activity_svg
class PrivacyTests(unittest.TestCase):
    def test_filter(self):
        base={"owner":{"login":"dapperdude404"},"name":"demo","visibility":"public","private":False}
        hidden=dict(base,name="SECRET",private=True,visibility="private")
        unknown=dict(base,name="UNKNOWN",visibility=None)
        self.assertEqual(public_only([base,hidden,unknown]),[base])
        self.assertNotIn("SECRET",render([base,hidden],{}))
    def test_activity(self):
        svg=activity_svg([{"public":False,"type":"PushEvent","created_at":"2026-01-01"},{"public":True,"type":"PushEvent","created_at":"2026-01-02"}])
        self.assertNotIn("2026-01-01",svg)
        self.assertIn("2026-01-02",svg)
if __name__=="__main__": unittest.main()
