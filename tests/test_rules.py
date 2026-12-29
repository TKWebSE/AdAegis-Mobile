import unittest
import re
from tools.rules import normalize,suffix_matches,dns_decision,safari_baseline,load_baseline

class RulesTest(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize(" ADS.Example.COM. "), "ads.example.com")
    def test_invalid(self):
        for val in ["ads.example/path","http://ads.example","a..example","*.example.com","127.0.0.1","a-.example","",None]:
            with self.subTest(val=val),self.assertRaises(ValueError):normalize(val)
    def test_suffix_boundaries(self):
        self.assertTrue(suffix_matches("a.ads.example","ads.example"))
        self.assertFalse(suffix_matches("notads.example","ads.example"))
    def test_disabled(self):
        self.assertEqual(dns_decision("ads.example",enabled=False,blocked=["ads.example"],allowed=[]),"allow")
    def test_deny_and_allow(self):
        self.assertEqual(dns_decision("x.ads.example",enabled=True,blocked=["ads.example"],allowed=[]),"block")
        self.assertEqual(dns_decision("x.ads.example",enabled=True,blocked=["ads.example"],allowed=["x.ads.example"]),"allow")
        self.assertEqual(dns_decision("localhost",enabled=True,blocked=["ads.example"],allowed=[]),"allow")
    def test_safari_rules_disabled_by_default(self):
        self.assertEqual(safari_baseline(load_baseline()),[])
    def test_safari_url_boundary(self):
        rule=safari_baseline(["ads.example"],enabled=True)[0]
        p=re.compile(rule["trigger"]["url-filter"],re.I)
        self.assertTrue(p.search("https://x.ads.example:443/file"))
        for val in ["https://evilads.example/file","https://ads.example.evil/file","https://good.example/ads.example","https://ads.example@evil.example/file"]:
            self.assertFalse(p.search(val))
        self.assertEqual(rule["trigger"]["load-type"],["third-party"])
    def test_baseline_count(self):
        self.assertEqual(len(load_baseline()),16)

if __name__ == "__main__":unittest.main()
