"""Build the hero video of the homepage from the two original Fulda 2024 highlight clips.

Usage (from this folder):  python -I build_hero.py <quellen_dir> <site_media_dir>

<quellen_dir>/fulda-2024/ must contain "TAG 2.mp4" and "TAG 3.mp4": the highlight videos of day 2 and day 3 of the
Erweckungskonferenz Fulda 2024 (3840x2160, 24 fps, 30 s each; see quellen/README.md).

Writes to <site_media_dir>:
  hero-fulda-2024.mp4        1280x720, silent, 49 s loop (day 2, then day 3)
  hero-fulda-2024-hoch.mp4   720x1280 for phones, with the 9:16 window placed shot by shot (CROPS below)
  hero-poster.jpg, hero-poster-hoch.jpg   first frame of each, shown until the video plays
Needs ffmpeg on the PATH. Takes a few minutes because the sources are 4K.
"""
import subprocess, sys, pathlib

src, media = (pathlib.Path(p) for p in sys.argv[1:3])

# Each clip opens with a red "FULDA TAG n" ribbon over the first shots and a whip pan, and ends with a black
# text card that starts fading in at frame 647/648. Only the clean footage in between is used: in CLIPS, (first
# frame, end frame not included).
# CROPS: (first frame of a shot, cx). The phone version cuts a 9:16 window (1216x2160) out of the 3840x2160
# frame, centred at cx * 3840, so that speakers and faces stay in view. Chosen shot by shot.
CROPS_TAG2 = [
    (61, 0.34),   # women at a table
    (73, 0.57),   # couple on a sofa
    (98, 0.48),   # man at a table
    (121, 0.46),  # woman speaking at a table
    (145, 0.66),  # preacher, right of the stage
    (165, 0.38),  # two women in profile
    (194, 0.53),  # seated men, purple hoodie
    (216, 0.66),  # woman praying at the lectern
    (240, 0.39),  # whip pan to a gesturing hand
    (267, 0.55),  # woman singing
    (291, 0.58),  # man preaching on stage
    (314, 0.51),  # speaker with microphone
    (338, 0.51),  # man in "Jesus Light" shirt
    (359, 0.54),  # man speaking
    (386, 0.54),  # standing speaker
    (410, 0.48),  # three seated men
    (432, 0.52),  # man in red reading
    (458, 0.61),  # man in "Jesus Light" shirt
    (482, 0.40),  # woman praying
    (505, 0.54),  # man with raised arm
    (530, 0.64),  # man looking up
    (541, 0.67),  # woman kneeling
    (555, 0.31),  # standing worshippers
    (567, 0.37),  # singers on stage
    (578, 0.56),  # woman singing
    (590, 0.40),  # woman praying, raised hand
    (600, 0.53),  # worshippers in shawl and pink
    (614, 0.35),  # man looking up
    (624, 0.57),  # pianist
    (634, 0.35),  # raised hand
]
CROPS_TAG3 = [
    (57, 0.46),   # standing worshippers
    (73, 0.29),   # girl singing
    (98, 0.42),   # man kneeling in prayer
    (121, 0.53),  # woman preaching
    (145, 0.41),  # smiling audience
    (165, 0.42),  # audience looking to the stage
    (194, 0.62),  # preacher by the cross
    (215, 0.44),  # foot washing bowl
    (239, 0.50),  # whip pan
    (244, 0.60),  # prayer circle
    (267, 0.38),  # men praying
    (291, 0.43),  # woman in orange praying with a girl
    (314, 0.70),  # man teaching
    (338, 0.53),  # listeners at tables
    (359, 0.54),  # man speaking
    (386, 0.47),  # speaker by the cross
    (410, 0.55),  # pinboard
    (434, 0.47),  # seated audience
    (458, 0.46),  # woman speaking
    (482, 0.52),  # two boys with a microphone
    (505, 0.56),  # girls on stage
    (530, 0.40),  # raised arms
    (541, 0.43),  # dancing
    (555, 0.27),  # man singing
    (560, 0.72),  # woman singing
    (567, 0.63),  # drummer
    (578, 0.62),  # singer with microphone
    (589, 0.45),  # men singing
    (600, 0.82),  # worship leader
    (614, 0.52),  # dancing
    (624, 0.70),  # dancing women
    (634, 0.53),  # girl in pink dancing
]
CLIPS = [
    ("TAG 2.mp4", (61, 647), CROPS_TAG2),
    ("TAG 3.mp4", (57, 647), CROPS_TAG3),
]
W, CROP_W = 3840, 1216  # 9:16 of 2160 is 1215; ffmpeg needs an even width for yuv420p
ENCODE = ["-an", "-sn", "-dn", "-map_metadata", "-1", "-c:v", "libx264", "-preset", "slow", "-crf", "26",
          "-profile:v", "high", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]


def crop_x(crops):
    """ffmpeg expression for the window's left edge; n is the source frame number."""
    xs = [min(max(round(cx * W - CROP_W / 2), 0), W - CROP_W) for _, cx in crops]
    expr = str(xs[-1])
    for (start, _), x in reversed(list(zip(crops[1:], xs[:-1]))):
        expr = f"if(lt(n,{start}),{x},{expr})"
    return expr


graph = []
for i, (_, (first, end), crops) in enumerate(CLIPS):
    assert crops[0][0] == first and all(a[0] < b[0] < end for a, b in zip(crops, crops[1:]))
    graph += [f"[{i}:v]split[full{i}][tall{i}]",
              f"[full{i}]trim=start_frame={first}:end_frame={end},setpts=PTS-STARTPTS[wide{i}]",
              f"[tall{i}]crop={CROP_W}:ih:'{crop_x(crops)}':0,"
              f"trim=start_frame={first}:end_frame={end},setpts=PTS-STARTPTS[high{i}]"]
graph += ["[wide0][wide1]concat=n=2:v=1:a=0,scale=1280:720:flags=lanczos[wide]",
          "[high0][high1]concat=n=2:v=1:a=0,scale=720:1280:flags=lanczos,setsar=1[high]"]

wide, high = media / "hero-fulda-2024.mp4", media / "hero-fulda-2024-hoch.mp4"
inputs = [arg for name, _, _ in CLIPS for arg in ("-i", src / "fulda-2024" / name)]
subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, inputs), "-filter_complex", ";".join(graph),
                "-map", "[wide]", *ENCODE, str(wide), "-map", "[high]", *ENCODE, str(high)], check=True)
for video, poster in ((wide, "hero-poster.jpg"), (high, "hero-poster-hoch.jpg")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-frames:v", "1", "-q:v", "5",
                    str(media / poster)], check=True)
print("hero done")
