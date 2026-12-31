"""Render original animations using Inkscape and FFmpeg; no external animation service."""
import argparse, concurrent.futures, subprocess, tempfile, shutil
from pathlib import Path
from animation_design import frame_svg, toolkit_frame, save_static, ASSETS

def create_animation(name, fn, frames, fps, width):
    with tempfile.TemporaryDirectory(prefix="profile-frames-") as tmp:
        work=Path(tmp)
        def make(i):
            svg=work/f"frame-{i:03d}.svg"
            png=work/f"frame-{i:03d}.png"
            svg.write_text(fn(i/frames),encoding="utf-8")
            subprocess.run(["inkscape",str(svg),"--export-type=png",f"--export-filename={png}",f"--export-width={width}"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(make,range(frames)))
        source=str(work/"frame-%03d.png")
        palette=str(work/"palette.png")
        output=ASSETS/f"{name}.gif"
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-vf","palettegen=max_colors=128:stats_mode=diff",palette],check=True)
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-framerate",str(fps),"-i",source,"-i",palette,"-lavfi","paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle","-loop","0",str(output)],check=True)
        if shutil.which("magick"):
            optimized=work/"optimized.gif"
            subprocess.run(["magick",str(output),"-coalesce","-layers","Optimize","-layers","OptimizeTransparency",str(optimized)],check=True)
            if optimized.stat().st_size<output.stat().st_size:
                shutil.copyfile(optimized,output)
        print(f"{name}: {frames} frames at {fps} fps; {output.stat().st_size:,} bytes",flush=True)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--hero-only",action="store_true")
    args=parser.parse_args()
    save_static()
    create_animation("hero",frame_svg,72,12,960)
    if not args.hero_only:create_animation("tech",toolkit_frame,40,10,960)
if __name__=="__main__":main()
