import sys,json,re,unittest,xml.etree.ElementTree as ET
from pathlib import Path
from datetime import date,timedelta
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from nocturne_design import A,PROJECTS,hero,skills,project
from refresh_nocturne import activity
from calendar_data import summarize
class ProfileTests(unittest.TestCase):
    def test_xml(self):
        for path in A.glob("*.svg"): ET.parse(path)
    def test_projects_and_readme(self):
        r=(A.parent.parent/"README.md").read_text()
        self.assertEqual(len(PROJECTS),10)
        self.assertEqual(r.count('width="49%"'),10)
        for slug,*_ in PROJECTS:self.assertIn(f"https://github.com/fatemehschavoshi/{slug}",r)
        for path in re.findall(r'src="([^"]+)"',r): self.assertTrue((A.parent.parent/path).is_file())
        self.assertLess(r.index("projects.svg"),r.index("activity.gif"))
    def test_animation_sources(self):
        self.assertNotEqual(hero(.2),hero(.7));self.assertNotEqual(skills(.2),skills(.7))
        for p in PROJECTS:self.assertNotEqual(project(p,.1),project(p,.6))
    def test_verified_calendar(self):
        d=json.loads((A/"public-snapshot.json").read_text());days=d["calendar"];result=summarize(days)
        self.assertEqual(len(days),365)
        for a,b in zip(days,days[1:]):self.assertEqual(date.fromisoformat(b["date"])-date.fromisoformat(a["date"]),timedelta(days=1))
        self.assertIn(f"{result[0]:,} contributions",activity(d,.4))
        self.assertNotEqual(activity(d,.2),activity(d,.7))
    def test_workflow(self):
        w=(A.parent.parent/".github/workflows/refresh-profile.yml").read_text()
        self.assertIn("scripts/refresh_nocturne.py",w);self.assertIn("assets/nocturne/activity.gif",w)
if __name__=="__main__":unittest.main()
