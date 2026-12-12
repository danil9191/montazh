"""Ролики и картинки для английской страницы (моушн-дизайн, 12.12.2026). Запуск: python tools/prep_en.py [id ...]
Для каждого ролика: media/<id>.mp4 (полный, 720 по короткой стороне), media/<id>-p.mp4 (превью 4 с без звука), media/<id>.jpg (обложка)."""
import shutil, subprocess, sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
M = SITE / "media"
K, S = Path(r"D:\work\shtab\kazino"), Path(r"D:\work\sunlight\stories")
# id: (исходник, секунда превью, crf)
V = {
    "frost":    (K / "v2/frost_fortune_v2.mp4", 6.0, 27),
    "tentacle": (K / "v3/tentacle_treasure.mp4", 12.0, 27),
    "honey":    (K / "v4/honey_heist.mp4", 1.0, 27),
    "karra":    (S / "_proba_karra_alive/karra_3d_v4.mp4", 0.6, 24),
    "pendant":  (S / "_proba_blender_jewel/blender_bowl.mp4", 0.3, 24),
    "harbor":   (K / "Финал_1_2.mp4", 20.0, 28),
    "room":     (S / "_proba_fall/fall_v9_3d.mp4", 0.5, 26),
    "talk":     (Path(r"D:\work\shtab\clip\готовые\en-sample-1\clip.mp4"), 2.0, 27),   # английский шортс, был на сайте с «да» Данила
    "frost45":  (K / "pack/out/frost_4x5.mp4", 6.0, 27),
    "frost11":  (K / "pack/out/frost_1x1.mp4", 6.0, 27),
    "frost169": (K / "pack/out/frost_16x9.mp4", 6.0, 27),
}
IMG = Path(r"D:\work\shtab\kazino\cv\img")
PICS = ["hook_A", "hook_B", "hook_C", "lang_pt", "lang_es", "lang_de", "karra_2d", "karra_k1", "karra_k3", "karra_k4", "karra_k5",
        "hf_1", "hf_3", "hf_5", "hf_9", "hf_12", "hf_16", "hf_20", "hf_26"]
SHORT = "scale='if(lt(iw,ih),720,-2)':'if(lt(iw,ih),-2,720)'"


def run(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True)


def video(i):
    src, t, crf = V[i]
    run("-i", src, "-vf", SHORT + ",format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-r", 30,
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", M / f"{i}.mp4")
    run("-ss", t, "-i", src, "-t", 4, "-an", "-vf", SHORT.replace("720", "400") + ",format=yuv420p", "-c:v", "libx264",
        "-preset", "slow", "-crf", 30, "-r", 30, "-movflags", "+faststart", M / f"{i}-p.mp4")
    run("-ss", t + 0.5, "-i", src, "-frames:v", 1, "-vf", SHORT, "-q:v", 4, "-strict", "unofficial", M / f"{i}.jpg")
    mb = (M / f"{i}.mp4").stat().st_size / 1e6
    print(f"{i}: {mb:.1f} МБ, превью {(M / f'{i}-p.mp4').stat().st_size / 1e3:.0f} КБ", flush=True)


def pics():
    for p in PICS:
        run("-i", IMG / f"{p}.jpg", "-vf", "scale='min(540,iw)':-2", "-q:v", 4, "-strict", "unofficial", M / f"{p}.jpg")
    print("картинки:", len(PICS))


if __name__ == "__main__":
    ids = sys.argv[1:] or list(V)
    for i in ids:
        video(i)
    if not sys.argv[1:]:
        pics()
