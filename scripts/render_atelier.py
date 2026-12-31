"""Regenerate optimized full-frame GIFs. Requires Inkscape, ffmpeg, optional ImageMagick."""
import concurrent.futures, subprocess, tempfile, shutil
from pathlib import Path
from atelier_design import A,PROJECTS,hero,skills,project,save_static
def render(name,fn,frames,fps):
    with tempfile.TemporaryDirectory(prefix="atelier-render-") as tmp:
        work=Path(tmp)
        def frame(i):
            s=work/f"frame-{i:03d}.svg";p=work/f"frame-{i:03d}.png"
            s.write_text(fn(i/frames),encoding="utf-8")
            subprocess.run(["inkscape",str(s),"--export-type=png",f"--export-filename={p}"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:list(pool.map(frame,range(frames)))
        source=str(work/"frame-%03d.png");palette=str(work/"palette.png");out=A/f"{name}.gif"
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-vf","palettegen=max_colors=160:stats_mode=full",palette],check=True)
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-i",palette,"-lavfi","paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle","-loop","0",str(out)],check=True)
        if shutil.which("magick"):
            opt=work/"opt.gif";subprocess.run(["magick",str(out),"-coalesce","-layers","Optimize","-layers","OptimizeTransparency",str(opt)],check=True)
            if opt.stat().st_size<out.stat().st_size:shutil.copyfile(opt,out)
        print(name,frames,out.stat().st_size,flush=True)
if __name__=="__main__":
    save_static()
    render("hero",hero,48,8)
    render("skills",skills,24,8)
    for p in PROJECTS:render(p[0],lambda t,p=p:project(p,t),16,8)
