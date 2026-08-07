from pathlib import Path
from datetime import datetime
from models.file_data import FileData


def scan_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        return None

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

    return files