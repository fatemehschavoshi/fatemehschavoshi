"""Generate four navy-themed, GIF-loop animations from original SVG frame art."""
import concurrent.futures, subprocess, tempfile, shutil
from pathlib import Path
from navy_design import hero,skills,featured,project,save_static,NAVY,PROJECTS
def render(name,fn,frames,fps):
    with tempfile.TemporaryDirectory(prefix="navy-render-") as tmp:
        work=Path(tmp)
        def make(i):
            s=work/f"frame-{i:03d}.svg";p=work/f"frame-{i:03d}.png"
            s.write_text(fn(i/frames),encoding="utf-8")
            subprocess.run(["inkscape",str(s),"--export-type=png",f"--export-filename={p}"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(make,range(frames)))
        source=str(work/"frame-%03d.png");palette=str(work/"palette.png");out=NAVY/f"{name}.gif"
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-vf","palettegen=max_colors=128:stats_mode=diff",palette],check=True)
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-i",palette,"-lavfi","paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle","-loop","0",str(out)],check=True)
        if shutil.which("magick"):
            opt=work/"opt.gif"
            subprocess.run(["magick",str(out),"-coalesce","-layers","Optimize","-layers","OptimizeTransparency",str(opt)],check=True)
            if opt.stat().st_size<out.stat().st_size:shutil.copyfile(opt,out)
        print(f"{name}: {frames} frames, {out.stat().st_size:,} bytes",flush=True)
if __name__=="__main__":
    save_static()
    render("hero",hero,72,12)
    render("skills",skills,40,10)
    for p in PROJECTS[:2]:
        render(p[0],lambda t,p=p:featured(p,t),32,8)
    for p in PROJECTS[-2:]:
        render(p[0],lambda t,p=p:project(p,t),32,8)
