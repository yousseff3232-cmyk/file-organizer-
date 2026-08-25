import shutil
import logging
from pathlib import Path



def setup_logger() -> logging.Logger:

    logger = logging.getLogger("FileOrganizerLogger")

    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler("organizer.log", encoding="utf-8")

        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger



def safe_move_file(file_path_str: str, dest_folder_str: str, logger: logging.Logger) -> None:

    file_path = Path(file_path_str)
    dest_folder = Path(dest_folder_str)

    if not file_path.exists():
        logger.warning(f"Missing File: الملف '{file_path.name}' غير موجود أو تم حذفه!")
        print(f"Warning: {file_path.name} not found.")
        return

    if not file_path.is_file():
        logger.warning(f"Not a File: العنصر '{file_path.name}' ليس ملفاً!")
        return

    dest_folder.mkdir(parents=True, exist_ok=True)
    new_file_path = dest_folder / file_path.name

    try:
        shutil.move(str(file_path), str(new_file_path))

        logger.info(f"Success: تم نقل '{file_path.name}' بنجاح إلى '{dest_folder.name}/'")
        print(f"Moved: {file_path.name} -> {dest_folder.name}/")

    except PermissionError:
        logger.error(f"Permission Denied: لا يوجد صلاحية لنقل '{file_path.name}'. تأكد أنه غير مفتوح.")
        print(f"Error: Permission denied for {file_path.name}")

    except Exception as e:
        # أي خطأ غير متوقع
        logger.error(f"Failed: حدث خطأ غير متوقع أثناء نقل '{file_path.name}'. السبب: {e}")
        print(f"Error moving {file_path.name}. Check organizer.log for details.")

if __name__ == "__main__":
    my_logger = setup_logger()

    my_logger.info("--- بدء عملية النقل التجريبية ---")

    safe_move_file("ghost_file.txt", "test_dest", my_logger)

    real_file = Path("test_log_file.txt")
    real_file.touch()
    safe_move_file(str(real_file), "test_dest", my_logger)

    print("Done! Check 'organizer.log' file in your project folder.")