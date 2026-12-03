"""Cuts the owner's two match clips into B-roll frame folders for the Hope and Mitchell reels (rights: the owner handed the files over for this use).
Crops are tight to the action and exclude everything the broadcaster added: the score bar (bottom), the league logo (top-left), the streaming watermark (top-right), the re-uploader's mark (top-right).
Clip A: IPL 2024 CSK v SRH, Chennai, 28 Apr 2024 (Mitchell's first IPL fifty), 1280x720: crop 800x533 at (260, 67) -> 920x613.   Clip B: West Indies v India T20I, Oct 2026 (Hope), 1080x1440: crop 1080x1200 at (0, 60) -> 700x778.
Shots run at 0.8x speed. Our narration runs over the clips; their audio is not used.   python3 make_hm_clips.py"""
import os, shutil, subprocess, sys
A = "data/licensed/clips/mitchell_50_v_srh_2024.mp4"; B = "data/licensed/clips/hope_v_india_t20i_2026.mp4"   # the owner's files, backed up with datasync push raw
CROP = {"A": ("crop=800:533:260:67,scale=920:613", A), "B": ("crop=1080:1200:0:60,scale=700:778", B)}
OUT = "out/clips_hm"; FPS = 30
CLIPS = {  # id: [(src, start, end), ...]
    "mit_open": [("A", 19.55, 21.0), ("A", 81.4, 83.3)],      # the six off Cummins (8.1), the four off Cummins (12.3)
    "mit_fifty": [("A", 74.0, 75.8), ("A", 109.0, 111.8)],   # helmet close-up, the grin after the fifty
    "mit_spin": [("A", 57.3, 59.0), ("A", 66.2, 68.3)],      # the two fours off Shahbaz Ahmed (11.1, 11.2)
    "hope_open": [("B", 0.0, 1.2), ("B", 5.3, 7.0), ("B", 9.7, 10.9)],
    "hope_close": [("B", 11.5, 12.8), ("B", 7.4, 8.7), ("B", 15.3, 16.7)],
}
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
