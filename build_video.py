#!/usr/bin/env python3
"""Build video.mp4 and keyframes.jpg for the Astral Age Sprint entry.

The video is a 60-second vertical (1080x1920, 24 fps) pilot for an 80s New
Age space magic fantasy series, starring an original character, Astra, a
hooded traveller. It is built end to end from original material:

- Four keyframe images generated with Muse's image generation from the
  prompts in PROMPTS.md (the same character description reused word for
  word, so Astra stays on-model across shots).
- Motion is added with ffmpeg: slow Ken Burns zooms/pans and fades, so
  every frame of the video is a frame of a shot that plays.
- Narration is original English voice-over made with local TTS
  (audio/vo1..vo5.mp3), mixed over an original synth pad synthesized
  with ffmpeg from layered sine waves.

Direct video generation was NOT used: Muse's built-in video generation is
region-blocked for this account (HTTP 403 video_not_available), so no
generated video clip exists. Nothing here is borrowed: no stock footage,
no sample music, no art or character from another property, no real
people.

Run from the repository root:  python3 build_video.py
Outputs: video.mp4, keyframes.jpg (the 8-still sheet, built with the exact
commands from the competition kit).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 24
SEG = 12            # seconds per segment
WIDTH, HEIGHT = 1080, 1920
DURATION = 60       # 5 segments x 12 s

# (image, zoompan filter, extra filter) — one 12 s shot each.
SEGMENTS = [
    ("keyframes/scene1-ridge.webp",
     "zoompan=z='1.00+0.16*on/287':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24",
     ""),
    ("keyframes/scene2-sigil.webp",
     "zoompan=z='1.04+0.16*on/287':x='(iw-iw/zoom)*on/287':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps=24",
     ""),
    ("keyframes/scene3-monoliths.webp",
     "zoompan=z='1.00+0.14*on/287':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24",
     ""),
    ("keyframes/scene4-face.webp",
     "zoompan=z='1.16-0.14*on/287':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24",
     ""),
    # Closing shot: the ridge again, zooming out, warmed up — the traveller
    # is remembered by the last shot, as the brief pictures it.
    ("keyframes/scene1-ridge.webp",
     "zoompan=z='1.14-0.14*on/287':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24",
     "eq=saturation=1.12:contrast=1.03,colorbalance=rs=0.04:bs=-0.03"),
]

# Voice-over start times (seconds) — one line per segment, 1 s in.
VO = [
    ("audio/vo1.mp3", 1),
    ("audio/vo2.mp3", 13),
    ("audio/vo3.mp3", 25),
    ("audio/vo4.mp3", 37),
    ("audio/vo5.mp3", 49),
]


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True, **kw)


def build_segments(tmp):
    paths = []
    for i, (img, zp, extra) in enumerate(SEGMENTS, 1):
        vf = f"scale=2160:3840,{zp}"
        if extra:
            vf += "," + extra
        vf += ",fade=t=in:st=0:d=0.75,fade=t=out:st=11.25:d=0.75,format=yuv420p"
        out = os.path.join(tmp, f"seg{i}.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate",
             str(FPS), "-t", str(SEG), "-i", os.path.join(ROOT, img),
             "-vf", vf, "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-r", str(FPS), out])
        paths.append(out)
    return paths


def build_pad(tmp):
    out = os.path.join(tmp, "pad.wav")
    freqs = ["110", "164.81", "220", "277.18"]
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for f in freqs:
        cmd += ["-f", "lavfi", "-i", f"sine=frequency={f}:duration={DURATION}"]
    cmd += ["-filter_complex",
            "[0][1][2][3]amix=inputs=4:normalize=0,"
            "tremolo=f=0.1:d=0.4,lowpass=f=1200,volume=0.12,apad",
            "-t", str(DURATION), out]
    run(cmd)
    return out


def build_vo(tmp):
    out = os.path.join(tmp, "vo_mix.wav")
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for path, _ in VO:
        cmd += ["-i", os.path.join(ROOT, path)]
    filt = ""
    for i, (_, start) in enumerate(VO):
        filt += f"[{i}]adelay={start * 1000}|{start * 1000}[v{i}];"
    filt += "".join(f"[v{i}]" for i in range(len(VO)))
    filt += f"amix=inputs={len(VO)}:normalize=0"
    cmd += ["-filter_complex", filt, "-t", str(DURATION), out]
    run(cmd)
    return out


def build_sheet(tmp):
    """The sheet, with the kit's exact commands."""
    video = os.path.join(ROOT, "video.mp4")
    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", video], check=True, capture_output=True,
        text=True).stdout.strip()
    d = float(dur)
    for i in range(8):
        t = (i + 0.5) * d / 8
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video,
             "-frames:v", "1", "-vf",
             "scale=248:441:force_original_aspect_ratio=decrease,"
             "pad=248:441:(ow-iw)/2:(oh-ih)/2:black",
             os.path.join(tmp, f"still-{i}.png")])
    sheet = os.path.join(ROOT, "keyframes.jpg")
    run(["ffmpeg", "-v", "error", "-y", "-i",
         os.path.join(tmp, "still-%d.png"), "-vf",
         "tile=4x2:padding=4:color=black", "-frames:v", "1", "-q:v", "3",
         sheet])
    return sheet


def verify():
    video = os.path.join(ROOT, "video.mp4")
    sheet = os.path.join(ROOT, "keyframes.jpg")
    info = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_name,width,height,r_frame_rate:stream=codec_type",
         "-show_entries", "format=duration,size",
         "-of", "default=noprint_wrappers=1", video],
        check=True, capture_output=True, text=True).stdout
    print(info)
    vsize = os.path.getsize(video)
    ssize = os.path.getsize(sheet)
    print(f"video.mp4: {vsize} bytes ({vsize / 1048576:.1f} MiB, cap 100 MiB)")
    print(f"keyframes.jpg: {ssize} bytes (gate cap 1 MiB)")
    assert vsize <= 100 * 1024 * 1024, "video over 100 MiB"
    assert ssize <= 1048576, "sheet over 1 MiB"
    print("OK: video and sheet within caps")


def main():
    tmp = os.path.join(ROOT, ".build-tmp")
    os.makedirs(tmp, exist_ok=True)
    segs = build_segments(tmp)
    pad = build_pad(tmp)
    vo = build_vo(tmp)
    concat = "[" + "][".join(str(i) for i in range(len(segs))) + "]"
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for s in segs:
        cmd += ["-i", s]
    cmd += ["-i", vo, "-i", pad, "-filter_complex",
            f"{concat}concat=n={len(segs)}:v=1:a=0[v];"
            f"[{len(segs)}][{len(segs) + 1}]amix=inputs=2:normalize=0[a]",
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
            "-movflags", "+faststart", "-t", str(DURATION),
            os.path.join(ROOT, "video.mp4")]
    run(cmd)
    build_sheet(tmp)
    verify()
    print("Built video.mp4 and keyframes.jpg")


if __name__ == "__main__":
    sys.exit(main())
