"""Build the local photos used on the homepage.

Usage (from this folder):  python -I build_photos.py <quellen_dir> <site_media_dir>

<quellen_dir> must contain (see quellen/README.md for where each file comes from):
  lobpreis.jpg          worship band photo from the old About page (2560x1707)
  stephane-profil.png   round profile picture of Stéphane Tchangang (screenshot, 285x272)
  stephane.jpg          older portrait of Stéphane (1066x1600) – only used if you switch back, see below
  newfire-2024/         the 10 photos of NEW FIRE Essen 2024 from Instagram (newfire-2024-01.jpg … -10.jpg, 1440x960)

Writes to <site_media_dir>: team-stephane.jpg (480x600), lobpreis-gemeinsam.jpg (1600 wide),
newfire-2024-01.jpg … -10.jpg (1440x960, copied unchanged) and newfire-2024-01-klein.jpg … (360x240 thumbnails).
Needs ffmpeg on the PATH.
"""
import shutil, subprocess, sys, pathlib

src, media = (pathlib.Path(p) for p in sys.argv[1:3])


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


# Portrait of Stéphane in the 4:5 frame of the team cards.
# The source is a round profile picture (circle centre about x=148, y=132, photo radius about 113 px
# inside the white ring). 140x175 at (79,45) is the largest 4:5 area that stays inside the circle;
# it is enlarged to 480x600 and lightly sharpened. If a larger original turns up, crop that instead.
ff("-i", src / "stephane-profil.png", "-vf",
   "crop=140:175:79:45,scale=480:600:flags=lanczos,unsharp=5:5:0.5:5:5:0",
   "-q:v", 3, media / "team-stephane.jpg")
# Previous version (photo in front of trees), 600x750 – to switch back, use this line instead
# and set width="600" height="750" on the <img> in index.html:
# ff("-i", src / "stephane.jpg", "-vf", "crop=600:750:110:200", "-q:v", 3, media / "team-stephane.jpg")

# Worship photo for the section "Gemeinsam mit Gemeinden vor Ort"
ff("-i", src / "lobpreis.jpg", "-vf", "scale=1600:-2", "-q:v", 4, media / "lobpreis-gemeinsam.jpg")

# NEW FIRE Essen 2024 (photo viewer in "Gemeinsam mit Gemeinden vor Ort"): the large photos are used
# as they come from Instagram (1440x960, no re-compression), plus a small version for the thumbnail row.
for photo in sorted((src / "newfire-2024").glob("newfire-2024-[0-9][0-9].jpg")):
    shutil.copyfile(photo, media / photo.name)
    ff("-i", photo, "-vf", "scale=360:-2:flags=lanczos", "-q:v", 4, media / f"{photo.stem}-klein.jpg")
print("photos done")
