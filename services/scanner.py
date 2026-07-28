from pathlib import Path
from datetime import datetime
from models.file_data import FileData
from services.analyzer import analyze_files, find_empty_folders

folder_path = input("Enter folder path: ")

folder = Path(folder_path)

if not folder.exists() or not folder.is_dir():
    print("Error: Folder does not exist!")
    exit()

files = []

for file in folder.rglob("*"):

    if ".git" in file.parts or "__pycache__" in file.parts:
        continue

    if file.is_file():

        info = file.stat()

        file_data = FileData(
            name=file.stem,
            extension=file.suffix,
            size=info.st_size,
            path=str(file),
            created_time=datetime.fromtimestamp(info.st_ctime),
            modified_time=datetime.fromtimestamp(info.st_mtime)
        )

        files.append(file_data)

print("\nFiles Found:\n")

for file in files:
    file.display()
    print("-" * 40)

# ---------- Phase 3 ----------

result = analyze_files(files)

print("\nLarge Files:", len(result["large_files"]))
print("Old Files:", len(result["old_files"]))
print("Screenshot Files:", len(result["screenshots"]))
print("ZIP Files:", len(result["zip_files"]))
print("Duplicate Groups:", len(result["duplicates"]))

empty_folders = find_empty_folders(folder_path)

print("Empty Folders:", len(empty_folders))