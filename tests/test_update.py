import datetime as dt
import sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import update as u
class TestUpdate(unittest.TestCase):
    def test_date(self):
        self.assertEqual(u.date("2026-12-05T07:00:00Z").hour,8)
        self.assertEqual(u.date("Fri, 04 Dec 2026 12:30:00 GMT").hour,13)
        self.assertIsNone(u.date("unknown"))
    def test_allowlist(self):
        s=u.SOURCES[0]
        self.assertTrue(u.allowed_host("https://m4sport.hu/boxutca/",s))
        for url in ("https://m4sport.hu.evil.com/","http://m4sport.hu/","https://x@m4sport.hu/"):
            self.assertFalse(u.allowed_host(url,s))
    def test_overlap(self):
        text="Ez az egyik egyszerű mondat amely minimum tizenkét szó hosszú és nem másolható le."
        self.assertTrue(u.excessive_overlap(text,text))
        self.assertFalse(u.excessive_overlap("Rövid átfogalmazás.",text))
    def test_sentences(self):
        self.assertEqual(len(u.sentences("Első mondat. Második mondat. Harmadik. Negyedik. Ötödik.")),5)
    @patch.object(u,"get")
    def test_discover(self,get):
        s=u.SOURCES[2]
        get.side_effect=[(b'<h2><a href="/belfold/2026/12/05/pelda">Egy fontos teszthir cime</a></h2>',s["home"]),Exception("rss")]
        candidates,_=u.discover(s)
        self.assertEqual(len(candidates),1)
        self.assertTrue(candidates[0]["url"].startswith("https://telex.hu/"))
    @patch.object(u,"get")
    def test_old_and_paywall(self,get):
        s=u.SOURCES[2];url="https://telex.hu/belfold/2026/12/05/pelda";now=dt.datetime(2026,12,5,12,tzinfo=u.TZ)
        c={"url":url,"date":None,"title":"Test","rank":0}
        get.return_value=(b'<script type="application/ld+json">{"@type":"NewsArticle","isAccessibleForFree":false}</script>',url)
        self.assertIsNone(u.retrieve(c,s,now))
        get.return_value=(b'<meta property="article:published_time" content="2026-12-01T10:00:00+01:00">',url)
        self.assertIsNone(u.retrieve(c,s,now))
if __name__=="__main__":unittest.main()
