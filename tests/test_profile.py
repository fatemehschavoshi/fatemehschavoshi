import sys
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from update_stats import render,week_counts,ASSETS
from navy_design import PROJECTS,NAVY,hero,skills

class ProfileTests(unittest.TestCase):
    def test_svg_files(self):
        for f in list(NAVY.glob("*.svg"))+[ASSETS/"stats.svg"]:ET.parse(f)
    def test_complete_inventory(self):
        readme=(ASSETS.parent/"README.md").read_text()
        self.assertEqual(len(PROJECTS),10)
        for p in PROJECTS:
            self.assertIn("/"+p[0]+'"',readme)
            self.assertTrue((NAVY/(p[0]+".svg")).exists())
        self.assertIn("https://github.com/fatemehschavoshi/fatemehschavoshi",readme)
    def test_animated_assets(self):
        readme=(ASSETS.parent/"README.md").read_text()
        for name in ("hero","skills","matra","reqlang","roll-a-ball-obstacle-challenge","the-lightkeepers"):
            self.assertIn(f"./assets/navy/{name}.gif",readme)
            self.assertTrue((NAVY/(name+".gif")).read_bytes().startswith(b"GIF89a"))
    def test_dynamic_dashboard(self):
        sample=render(dict(repos=42,followers=19,stars=3,languages={"Python":3,"C":2,"C#":1,"HTML":1,"Java":1},recent=[{"name":"my-project","date":"2026-12-31"}],stamp="2026-12-31 UTC",initial=False))
        ET.fromstring(sample);self.assertIn("42",sample);self.assertIn("Other",sample);self.assertIn("my-project",sample)
    def test_empty(self):
        sample=render(dict(repos=0,followers=0,stars=None,languages={},recent=[],stamp="test",initial=True))
        ET.fromstring(sample);self.assertIn("No language data",sample);self.assertIn("No recent public repo",sample)
    def test_different_frames(self):
        self.assertNotEqual(hero(.1),hero(.6));self.assertNotEqual(skills(.2),skills(.7))
if __name__=="__main__":unittest.main()
