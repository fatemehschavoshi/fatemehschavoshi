"""Render real multi-frame animations. Requires Inkscape and FFmpeg, no browser or SVG animation runtime."""
import concurrent.futures,subprocess,tempfile,shutil
from pathlib import Path
from velvet_design import A,hero
def render(name,fn,frames,fps):
    A.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="velvet-render-") as tmp:
        work=Path(tmp)
        def frame(i):
            s=work/f"frame-{i:03d}.svg";p=work/f"frame-{i:03d}.png"
            s.write_text(fn(i/frames),encoding="utf-8")
            subprocess.run(["inkscape",str(s),"--export-type=png",f"--export-filename={p}"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(frame,range(frames)))
        source=str(work/"frame-%03d.png");palette=str(work/"palette.png");dest=work/"output.gif"
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-vf","palettegen=max_colors=224:stats_mode=full",palette],check=True)
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-i",palette,"-lavfi","paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle","-loop","0",str(dest)],check=True)
        # Optional lossless GIF frame optimization; original is retained if unavailable or unsuccessful.
        magick=shutil.which("magick") or shutil.which("convert")
        if magick:
            opt=work/"optimized.gif"
            result=subprocess.run([magick,str(dest),"-coalesce","-layers","Optimize",str(opt)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            if result.returncode==0 and opt.is_file() and opt.stat().st_size<dest.stat().st_size:
                dest=opt
        shutil.copyfile(dest,A/f"{name}.gif")
        print(f"{name}: {frames} frames at {fps} fps, {(A/f'{name}.gif').stat().st_size:,} bytes",flush=True)
if __name__=="__main__":
    render("hero",hero,56,4)
