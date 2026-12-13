from pathlib import Path
import shutil
import time

FOLDERS = {
    ".pdf": "Documents",
    ".jpg": "Pictures",
    ".png": "Images",
    ".mp3": "Music"
}

desktop = Path("Desktop")
start = time.perf_counter()
moved = 0

for file in sorted(desktop.iterdir()):
    ext = file.suffix.lower()
    if ext in FOLDERS:
        target = desktop / FOLDERS[ext]
        target.mkdir(exist_ok=True)
        shutil.move(file, target / file.name)
        print(f"{file.name} -> {target.name}")
        moved += 1

secs = time.perf_counter() - start
print(f"Done: {moved} files in {secs: 3f}s")