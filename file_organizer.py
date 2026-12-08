from pathlib import Path

folder = Path(input("Enter the directory path: "))

for item in folder.iterdir():
    if item.is_file():
        (folder / item.suffix).mkdir(parents=True, exist_ok=True)