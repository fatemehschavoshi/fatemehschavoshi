import sys,json,re,unittest
from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from signature_design import PROJECTS,SIG,ASSETS,hero,skills,project
from calendar_data import summarize,parse_calendar
from update_stats import render

class ProfileTests(unittest.TestCase):
    def test_svg_files(self):
        for f in list(SIG.glob("*.svg"))+[ASSETS/"stats.svg"]: ET.parse(f)
    def test_inventory_and_links(self):
        readme=(ASSETS.parent/"README.md").read_text()
        self.assertEqual(len(PROJECTS),10)
        for p in PROJECTS:
            self.assertIn("/"+p[0]+'"',readme)
            self.assertTrue((SIG/(p[0]+".svg")).exists())
        self.assertEqual(readme.count("<details open>"),3)
        for anchor in re.findall(r'href="#([^"]+)"',readme):
            self.assertIn(f'name="{anchor}"',readme)
        for link in re.findall(r'src="([^"]+)"',readme):
            self.assertTrue((ASSETS.parent/link).is_file(),link)
    def test_animated_assets(self):
        readme=(ASSETS.parent/"README.md").read_text()
        for name in ["hero","skills"]+[p[0] for p in PROJECTS]:
            self.assertIn(f"./assets/signature/{name}.gif",readme)
            self.assertTrue((SIG/(name+".gif")).read_bytes().startswith(b"GIF89a"))
    def test_calendar(self):
        days=json.loads((ASSETS/"dashboard"/"calendar-snapshot.json").read_text())
        self.assertEqual(len(days),365)
        total,active,streak=summarize(days)
        self.assertEqual(total,sum(d["count"] for d in days))
        svg=render(dict(repos=11,followers=8,stars=15,languages={"Python":6,"C#":2,"JavaScript":1,"C":1},recent=[],calendar=days,stamp="test",initial=True))
        ET.fromstring(svg)
        for s in [f"{total:,} contributions",f"{active} active days",f"{streak}-day longest streak",days[0]["date"],days[-1]["date"]]:self.assertIn(s,svg)
    def test_calendar_parser(self):
        html='<td id="x" data-date="2026-01-01" data-level="1"></td><tool-tip for="x">2 contributions on January 1st.</tool-tip>'
        self.assertEqual(parse_calendar(html,date(2026,1,1),date(2026,1,1)),[{"date":"2026-01-01","count":2,"level":1}])
        with self.assertRaises(ValueError):parse_calendar("",date(2026,1,1),date(2026,1,1))
    def test_empty(self):
        value=render(dict(repos=0,followers=0,stars=None,languages={},recent=[],calendar=[],stamp="test",initial=True))
        ET.fromstring(value);self.assertIn("No language data",value);self.assertIn("Annual contribution calendar is unavailable",value)
    def test_different_frames(self):
        self.assertNotEqual(hero(.1),hero(.6));self.assertNotEqual(skills(.2),skills(.7))
        for p in PROJECTS:self.assertNotEqual(project(p,.17,p[0] in ("matra","reqlang")),project(p,.63,p[0] in ("matra","reqlang")))
if __name__=="__main__":unittest.main()
