import sys,json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from dashboard_design import PROJECTS,DASH,ASSETS,hero,skills
from calendar_data import summarize,parse_calendar
from update_stats import render

class ProfileTests(unittest.TestCase):
    def test_svg_files(self):
        for f in list(DASH.glob("*.svg"))+[ASSETS/"stats.svg"]: ET.parse(f)
    def test_complete_inventory(self):
        readme=(ASSETS.parent/"README.md").read_text()
        self.assertEqual(len(PROJECTS),10)
        for p in PROJECTS:
            self.assertIn("/"+p[0]+'"',readme)
            self.assertTrue((DASH/(p[0]+".svg")).exists())
        self.assertEqual(readme.count("<details open>"),3)
    def test_animated_assets(self):
        readme=(ASSETS.parent/"README.md").read_text()
        for name in ("hero","skills","matra","reqlang","roll-a-ball-obstacle-challenge","the-lightkeepers"):
            self.assertIn(f"./assets/dashboard/{name}.gif",readme)
            self.assertTrue((DASH/(name+".gif")).read_bytes().startswith(b"GIF89a"))
    def test_calendar(self):
        days=json.loads((DASH/"calendar-snapshot.json").read_text())
        self.assertEqual(len(days),365)
        self.assertEqual(summarize(days),(186,106,18))
        svg=render(dict(repos=11,followers=8,stars=15,languages={"Python":6,"C#":2,"JavaScript":1,"C":1},recent=[],calendar=days,stamp="test",initial=True))
        ET.fromstring(svg)
        for text in ["186 contributions","106 active days","18-day longest streak","2026-01-01","2026-12-31"]:self.assertIn(text,svg)
    def test_calendar_parser(self):
        html='<td id="x" data-date="2026-01-01" data-level="1"></td><tool-tip for="x">2 contributions on January 1st.</tool-tip>'
        days=parse_calendar(html,date(2026,1,1),date(2026,1,1))
        self.assertEqual(days,[{"date":"2026-01-01","count":2,"level":1}])
        with self.assertRaises(ValueError):parse_calendar("",date(2026,1,1),date(2026,1,1))
    def test_empty(self):
        value=render(dict(repos=0,followers=0,stars=None,languages={},recent=[],calendar=[],stamp="test",initial=True))
        ET.fromstring(value);self.assertIn("No language data",value);self.assertIn("Annual contribution calendar not available",value)
    def test_different_frames(self):
        self.assertNotEqual(hero(.1),hero(.6));self.assertNotEqual(skills(.2),skills(.7))
if __name__=="__main__":unittest.main()
