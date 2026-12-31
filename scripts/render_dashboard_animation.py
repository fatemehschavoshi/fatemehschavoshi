"""Build optimized loop GIFs with Inkscape/FFmpeg. Existing render helper is reusable."""
from render_navy_animation import render as _render
from dashboard_design import hero,skills,main_project,project,save_static,DASH,PROJECTS
import render_navy_animation
render_navy_animation.NAVY=DASH
if __name__=="__main__":
    save_static()
    _render("hero",hero,96,12)
    _render("skills",skills,40,10)
    for p in PROJECTS[:2]:_render(p[0],lambda t,p=p:main_project(p,t),32,8)
    for p in PROJECTS[-2:]:_render(p[0],lambda t,p=p:project(p,t),32,8)
