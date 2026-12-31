import sys
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from update_stats import render, week_counts, ASSETS
from animation_design import V3_PROJECTS as PROJECTS

class ProfileTests(unittest.TestCase):
    def test_svg_files(self):
        for f in ASSETS.glob("*.svg"):
            ET.parse(f)
    def test_project_links(self):
        readme=(ASSETS.parent/"README.md").read_text()
        for p in PROJECTS:
            self.assertIn("/"+p[0]+'"',readme)
            self.assertTrue((ASSETS/(p[0]+".svg")).exists())
    def test_animated_assets(self):
        readme=(ASSETS.parent/"README.md").read_text()
        for name in ("hero","tech"):
            asset=ASSETS/(name+".gif")
            self.assertIn(f"./assets/{name}.gif",readme)
            self.assertTrue(asset.read_bytes().startswith(b"GIF89a"))
    def test_dynamic_dashboard(self):
        result=render({"repos":42,"followers":19,"stars":3,"languages":{"Python":3,"C":2,"C#":1,"Jupyter Notebook":1,"HTML":1},"lang_note":"Owned public repositories","activity":[0,1,3,2,0,3,5,7,1,0,2,8],"stamp":"2026-12-31 UTC","initial":False})
        ET.fromstring(result);self.assertIn("DAILY SYNC",result);self.assertIn("42",result);self.assertIn("Other",result)
    def test_empty_data(self):
        value=render(dict(repos=0,followers=0,stars=None,languages={},lang_note="None",activity=None,stamp="test",initial=True))
        ET.fromstring(value);self.assertIn("No language data",value);self.assertIn("Activity not yet synced",value)
    def test_weeks(self):
        result=week_counts([{"created_at":"2026-12-28T01:00:00Z"},{"created_at":"2026-12-29T00:00:00Z"},{"created_at":"2025-01-01T00:00:00Z"}],date(2026,12,31))
        self.assertEqual(result[-1],2);self.assertEqual(sum(result),2)

if __name__=="__main__": unittest.main()
