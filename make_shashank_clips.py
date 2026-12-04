"""Cuts the owner's two Shashank Singh match clips into B-roll frame folders (rights: the owner handed the files over for this use, 4 Dec 2026).
Crops exclude the broadcaster's score bar (bottom), league logo (top-left) and the re-uploader's headline.
Clip A: IPL 2024 Gujarat v Punjab, Ahmedabad, 4 Apr 2024 (61* off 29 chase), 1280x720: crop 800x533 at (260, 67) -> 920x613.
Clip R: IPL 2025 final RCB v PBKS, Ahmedabad, 3 Jun 2025, a 720x1280 re-upload with the match video in the band y 496-901: crop 530x353 at (120, 502) -> 920x613.
Shots run at 0.8x speed; their audio is not used.   python3 make_shashank_clips.py"""
import os, shutil, subprocess
A = "data/licensed/clips/shashank_chase_gt.mp4"; R = "data/licensed/clips/shashank_61_rcb_final.mp4"
CROP = {"A": ("crop=800:533:260:67,scale=920:613", A), "R": ("crop=530:353:120:502,scale=920:613", R)}
OUT = "out/clips_sh"; FPS = 30
CLIPS = {
    "gt_a": [("A", 63.0, 65.4), ("A", 74.6, 77.0), ("A", 118.1, 120.5), ("A", 157.0, 159.0)],   # 96-4, 103-4 (Shashank on strike), 132-5, the last overs
    "fin_a": [("R", 13.5, 15.1), ("R", 28.4, 30.0), ("R", 53.0, 55.4)],      # the final, 16th-18th overs
    "fin_c": [("R", 95.0, 96.9), ("R", 104.0, 105.9), ("R", 119.5, 121.0)],  # the last two overs
    "fin": [("R", 13.5, 15.1), ("R", 28.4, 30.0), ("R", 53.0, 55.4), ("R", 95.0, 96.9), ("R", 104.0, 105.9), ("R", 119.5, 121.0)],   # the final: 16th-18th overs, then the last two
}
STILLS = {  # id: (source image, crop box or None, canvas (w, h), pad colour or None); the owner's photos, watermarks cropped out
    "st_table": ("data/licensed/in/pbks_auction_table1.jpg", (46, 0, 553, 338), (920, 613), None),
    "st_paddle": ("data/licensed/in/pbks_preity_paddle.jpg", (110, 0, 732, 415), (920, 613), None),
    "st_sky": ("data/licensed/in/pbks_auction_table2.jpg", (100, 130, 1600, 1130), (920, 613), None),
    "st_auct": ("data/licensed/in/auctioneer_mallika.jpg", (180, 0, 630, 300), (920, 613), None),
    "st_post": ("data/licensed/in/pbks_preity_post.jpg", (0, 0, 554, 492), (700, 778), (246, 242, 234)),   # the post, minus the re-poster's mark
}
def still(cid):
    from PIL import Image
    src, box, (w, h), pad = STILLS[cid]; im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    d = f"{OUT}/{cid}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    if pad: k = w / im.width; im = im.resize((w, round(im.height * k)), Image.LANCZOS); cv = Image.new("RGB", (w, h), pad); cv.paste(im, (0, (h - im.height) // 2)); im = cv
    else: im = im.resize((w, h), Image.LANCZOS)
    im.save(f"{d}/f0001.jpg", quality=95); return 1
def build(cid):
    d = f"{OUT}/{cid}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); n = 0
    for k, (src, t0, t1) in enumerate(CLIPS[cid]):
        vf, path = CROP[src]; tmp = f"{d}/_s{k}"; os.makedirs(tmp)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", path, "-vf", f"{vf},setpts=1.25*PTS,fps={FPS}", "-q:v", "2", f"{tmp}/f%04d.jpg"], check=True)
        for f in sorted(os.listdir(tmp)): n += 1; os.rename(f"{tmp}/{f}", f"{d}/f{n:04d}.jpg")
        shutil.rmtree(tmp)
    return n
if __name__ == "__main__":
    for cid in CLIPS: print(cid, build(cid), "frames")
    for cid in STILLS: print(cid, still(cid), "still")
