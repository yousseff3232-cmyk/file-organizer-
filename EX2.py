import shutil
from pathlib import Path
from datetime import datetime


def organize_by_date(source_folder: str, destination_folder: str) -> None:

    src_path = Path(source_folder)
    dest_path = Path(destination_folder)

    if not src_path.exists() or not src_path.is_dir():
        print(f"Error: The source folder '{source_folder}' does not exist.")
        return

    dest_path.mkdir(parents=True, exist_ok=True)

    for item in src_path.iterdir():
        if item.is_file():
            try:
                modification_time = item.stat().st_mtime

                date_object = datetime.fromtimestamp(modification_time)

                folder_name = date_object.strftime("%Y-%m")

                date_folder = dest_path / folder_name
                date_folder.mkdir(exist_ok=True)

                new_file_path = date_folder / item.name

                shutil.move(str(item), str(new_file_path))
                print(f"Moved: {item.name} -> {folder_name}/")

            except Exception as e:
                print(f"Failed to move {item.name}. Reason: {e}")



if __name__ == "__main__":
    SOURCE = "test_source_date"
    DEST = "test_dest_date"

    Path(SOURCE).mkdir(exist_ok=True)

    print("Starting organization by modification date...")
    organize_by_date(SOURCE, DEST)
    print("Done!")