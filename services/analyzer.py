from pathlib import Path
from datetime import datetime
from config import LARGE_FILE_MB, OLD_FILE_DAYS


def analyze_files(files):
    large_files = []
    old_files = []
    screenshots = []
    zip_files = []
    duplicates = {}

    current_time = datetime.now()

    for file in files:

        
        if file.size >= LARGE_FILE_MB * 1024 * 1024:
            large_files.append(file)

        
        age = (current_time - file.modified_time).days
        if age >= OLD_FILE_DAYS:
            old_files.append(file)

        
        if "screenshot" in file.name.lower():
            screenshots.append(file)

        
        if file.extension.lower() == ".zip":
            zip_files.append(file)

        
        key = (file.name, file.size)
        duplicates.setdefault(key, []).append(file)

    duplicate_files = [
        group for group in duplicates.values() if len(group) > 1
    ]

    return {
        "large_files": large_files,
        "old_files": old_files,
        "screenshots": screenshots,
        "zip_files": zip_files,
        "duplicates": duplicate_files,
    }


def find_empty_folders(folder_path):
    empty = []

    for folder in Path(folder_path).rglob("*"):
        if folder.is_dir():
            if not any(folder.iterdir()):
                empty.append(folder)

    return empty