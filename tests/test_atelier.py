import json,sys,re,unittest,xml.etree.ElementTree as ET
from datetime import date,timedelta
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from atelier_design import PROJECTS,A,hero,skills,project
from calendar_data import summarize,parse_calendar
from refresh_atelier import overview,calendar
class Tests(unittest.TestCase):
    def test_assets_all_valid(self):
        for p in A.glob("*.svg"):ET.parse(p)
    def test_complete_project_inventory(self):
        readme=(A.parent.parent/"README.md").read_text()
        self.assertEqual(len(PROJECTS),10)
        for p in PROJECTS:
            self.assertIn("https://github.com/fatemehschavoshi/"+p[0]+'"',readme)
            self.assertTrue((A/(p[0]+".gif")).exists())
        for src in re.findall(r'src="([^"]+)"',readme):
            self.assertTrue((A.parent.parent/src).is_file(),src)
    def test_animated_frames(self):
        for name in ["hero","skills"]+[p[0] for p in PROJECTS]:
            self.assertTrue((A/(name+".gif")).read_bytes().startswith(b"GIF89a"))
        self.assertNotEqual(hero(.21),hero(.72))
        self.assertNotEqual(skills(.21),skills(.72))
        for p in PROJECTS:self.assertNotEqual(project(p,.21),project(p,.72))
    def test_actual_calendar(self):
        data=json.loads((A/"public-snapshot.json").read_text());days=data["calendar"]
        self.assertEqual(len(days),365)
        self.assertEqual([date.fromisoformat(days[n]["date"])-date.fromisoformat(days[n-1]["date"]) for n in range(1,365)],[timedelta(days=1)]*364)
        total,active,best=summarize(days)
        self.assertEqual(total,sum(d["count"] for d in days))
        self.assertEqual(active,sum(d["count"]>0 for d in days))
        for s in [overview(data),calendar(data)]:ET.fromstring(s)
        self.assertIn(f"{total:,} contributions",calendar(data))
        self.assertIn(f"{active} active days",calendar(data))
        self.assertIn(f"{best}-day longest streak",calendar(data))
    def test_parser(self):
        html='<td id="x" data-date="2026-01-01" data-level="1"></td><tool-tip for="x">2 contributions on January 1st.</tool-tip>'
        day=date(2026,1,1)
        self.assertEqual(parse_calendar(html,day,day),[{"date":"2026-01-01","count":2,"level":1}])
        with self.assertRaises(ValueError):parse_calendar("",day,day)
    def test_workflow_writes_current_assets(self):
        workflow=(A.parent.parent/".github/workflows/refresh-profile.yml").read_text()
        self.assertIn("scripts/refresh_atelier.py",workflow)
        self.assertIn("assets/atelier/overview.svg assets/atelier/calendar.svg assets/atelier/public-snapshot.json",workflow)
if __name__=="__main__":unittest.main()
