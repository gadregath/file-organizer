from pathlib import Path
import shutil
import sys

folder = Path(input("Enter the directory path: "))

if not folder.is_dir():
    print("Type an existent directory path")
    sys.exit(1)

def rename_file(destination_dir, file_path):
    file_counter = 1
    new_file_name = f"{file_path.stem}_{file_counter}{file_path.suffix}"
    while (destination_dir / new_file_name).exists():
        file_counter += 1
        new_file_name = f"{file_path.stem}_{file_counter}{file_path.suffix}"
    shutil.move(file_path, destination_dir / new_file_name)

for item in folder.iterdir():
    if item.is_file():
        if item.suffix == "":                
            (folder / "no_extension").mkdir(parents=True, exist_ok=True)
            if (folder / "no_extension" / item.name).exists():
                rename_file(folder / "no_extension", item)
            else:
                shutil.move(item, folder / "no_extension")
        else:
            (folder / item.suffix).mkdir(parents=True, exist_ok=True)
            if (folder / item.suffix / item.name).exists():
                rename_file(folder / item.suffix, item)
            else:
                shutil.move(item, folder / item.suffix)

    if item.is_dir():
        for subitem in item.iterdir():
            if subitem.is_file():
                if subitem.suffix == "":
                    if item.name != "no_extension":
                        (folder / "no_extension").mkdir(parents=True, exist_ok=True)
                        if (folder / "no_extension" / subitem.name).exists():
                            rename_file(folder / "no_extension", subitem)
                        else:
                            shutil.move(subitem, folder / "no_extension")
                else:
                    if subitem.suffix != item.name:
                        (folder / subitem.suffix).mkdir(parents=True, exist_ok=True)
                        if (folder / subitem.suffix / subitem.name).exists():
                            rename_file(folder / subitem.suffix, subitem)
                        else:
                            shutil.move(subitem, folder / subitem.suffix)