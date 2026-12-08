from pathlib import Path
import shutil
import sys

folder = Path(input("Enter the directory path: "))

if not folder.is_dir():
    print("Type an existent directory path")
    sys.exit(1)


for item in folder.iterdir():
    if item.is_file():
        (folder / item.suffix).mkdir(parents=True, exist_ok=True)
        shutil.move(item, folder / item.suffix)

    if item.is_dir():
        for subitem in item.iterdir():
            if subitem.is_file():
                if subitem.suffix != item.name:
                    (folder / subitem.suffix).mkdir(parents=True, exist_ok=True)
                    shutil.move(subitem, folder / subitem.suffix)
