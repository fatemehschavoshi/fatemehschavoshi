import sys,json,re,unittest,xml.etree.ElementTree as ET
from datetime import date,timedelta
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from velvet_design import A,PROJECTS,hero,skills,project,HEAT
from refresh_velvet import activity
from calendar_data import summarize
class ProfileTests(unittest.TestCase):
    def test_xml(self):
        for p in A.glob("*.svg"):ET.parse(p)
    def test_links(self):
        r=(A.parent.parent/"README.md").read_text()
        self.assertEqual(r.count('width="49%"'),10)
        for slug,*_ in PROJECTS:self.assertIn("https://github.com/fatemehschavoshi/"+slug,r)
        for p in re.findall(r'src="([^"]+)"',r):self.assertTrue((A.parent.parent/p).exists())
        self.assertLess(r.index("projects.svg"),r.index("activity.svg"))
    def test_motion(self):
        self.assertIn("portraitHue 14s",hero())
        self.assertIn("hue-rotate(54deg)",hero())
        self.assertNotIn("scanMove",hero())
        self.assertIn("values=\"54.000\"",hero(.5))
        self.assertNotEqual(hero(0),hero(.5))
        for s in [hero(),skills(),*[project(p) for p in PROJECTS]]:
            self.assertIn("prefers-reduced-motion",s)
    def test_calendar_and_stable_color(self):
        d=json.loads((A/"public-snapshot.json").read_text());days=d["calendar"];total,active,streak=summarize(days)
        self.assertEqual(len(days),365)
        for a,b in zip(days,days[1:]):self.assertEqual(date.fromisoformat(b["date"])-date.fromisoformat(a["date"]),timedelta(days=1))
        s=activity(d)
        self.assertIn(f"{total:,} contributions",s)
        self.assertIn("Less",s);self.assertIn("More",s)
        for c in HEAT:self.assertIn(c,s)
        self.assertNotIn("sweep",s)
    def test_workflow(self):
        s=(A.parent.parent/".github/workflows/refresh-profile.yml").read_text()
        self.assertIn("assets/velvet/activity.svg",s)
        self.assertIn("scripts/refresh_velvet.py",s)
if __name__=="__main__":unittest.main()
