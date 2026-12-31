"""Render optimized GIFs from original animation frames."""
import render_navy_animation as renderer
from signature_design import SIG,PROJECTS,hero,skills,project,save_static
renderer.NAVY=SIG
if __name__=="__main__":
    save_static()
    renderer.render("hero",hero,80,10)
    renderer.render("skills",skills,48,8)
    for p in PROJECTS:
        renderer.render(p[0],lambda t,p=p:project(p,t,p[0] in ("matra","reqlang")),24,8)
