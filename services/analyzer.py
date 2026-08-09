from pathlib import Path
from datetime import datetime
from config import (
    LARGE_FILE_MB,
    OLD_FILE_DAYS,
    SCREENSHOT_KEYWORDS,
    ZIP_EXTENSIONS,
)


def analyze_files(files):
    large_files = []
    old_files = []
    screenshots = []
    zip_files = []
    duplicates = {}

    current_time = datetime.now()

    for file in files:

        # Large Files
        if file.size >= LARGE_FILE_MB * 1024 * 1024:
            large_files.append(file)

        # Old Files
        age = (current_time - file.modified_time).days
        if age >= OLD_FILE_DAYS:
            old_files.append(file)

        # Screenshot Files
        if any(
            keyword.lower() in file.name.lower()
            for keyword in SCREENSHOT_KEYWORDS
        ):
            screenshots.append(file)

        # Archive / ZIP Files
        if file.extension.lower() in ZIP_EXTENSIONS:
            zip_files.append(file)

        # Duplicate Detection (Name + Size)
        key = (file.name.lower(), file.size)
        duplicates.setdefault(key, []).append(file)

    duplicate_files = [
        group
        for group in duplicates.values()
        if len(group) > 1
    ]

    return {
        "large_files": large_files,
        "old_files": old_files,
        "screenshots": screenshots,
        "zip_files": zip_files,
        "duplicates": duplicate_files,
    }


def find_empty_folders(folder_path):
    empty_folders = []

    for folder in Path(folder_path).rglob("*"):
        if folder.is_dir():
            try:
                if not any(folder.iterdir()):
                    empty_folders.append(folder)
            except PermissionError:
                continue

    return empty_folders