import shutil
from pathlib import Path


def organize_by_extension(source_folder: str, destination_folder: str) -> None:

    src_path = Path(source_folder)
    dest_path = Path(destination_folder)

    if not src_path.exists() or not src_path.is_dir():
        print(f"Error: The source folder '{source_folder}' does not exist.")
        return

    dest_path.mkdir(parents=True, exist_ok=True)

    for item in src_path.iterdir():
        if item.is_file():
            file_extension = item.suffix.replace('.', '')

            if not file_extension:
                file_extension = 'others'

            extension_folder = dest_path / file_extension

            extension_folder.mkdir(exist_ok=True)

            new_file_path = extension_folder / item.name

            try:
                shutil.move(str(item), str(new_file_path))
                print(f"Moved: {item.name} -> {file_extension}/")
            except Exception as e:
                print(f"Failed to move {item.name}. Reason: {e}")



if __name__ == "__main__":
    SOURCE = "test_source"
    DEST = "test_dest"

    Path(SOURCE).mkdir(exist_ok=True)

    print("Starting organization by extension...")
    organize_by_extension(SOURCE, DEST)
    print("Done!")