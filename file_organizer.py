from pathlib import Path
import shutil

folder = Path(input("Enter the directory path: "))

for item in folder.iterdir():
    if item.is_file():
        (folder / item.suffix).mkdir(parents=True, exist_ok=True)
        shutil.move(item, folder / item.suffix)