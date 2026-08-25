import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
import logging
from pathlib import Path
from datetime import datetime


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("MasterFileOrganizer")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler("organizer_master.log", encoding="utf-8")
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def organize_files(source_dir: str, dest_dir: str, method: str, logger: logging.Logger) -> None:
    src_path = Path(source_dir)
    dest_path = Path(dest_dir)

    if not src_path.exists() or not src_path.is_dir():
        logger.error(f"Source folder not found: {source_dir}")
        raise ValueError("مجلد المصدر غير موجود!")

    dest_path.mkdir(parents=True, exist_ok=True)
    logger.info(f"--- بدء عملية الترتيب بطريقة: {method} ---")

    for item in src_path.iterdir():
        if not item.is_file():
            continue
        try:
            if method == "extension":
                folder_name = item.suffix.replace('.', '') or 'others'
            elif method == "date":
                mtime = item.stat().st_mtime
                folder_name = datetime.fromtimestamp(mtime).strftime("%Y-%m")
            else:
                folder_name = "uncategorized"

            target_folder = dest_path / folder_name
            target_folder.mkdir(exist_ok=True)
            new_file_path = target_folder / item.name
            shutil.move(str(item), str(new_file_path))
            logger.info(f"Moved: '{item.name}' -> '{folder_name}/'")

        except PermissionError:
            logger.error(f"Permission Denied: الملف '{item.name}' مستخدم حالياً.")
        except Exception as e:
            logger.error(f"Failed to move '{item.name}': {e}")

    logger.info("--- تمت العملية بنجاح ---")

def browse_folder(path_var: tk.StringVar) -> None:
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        path_var.set(folder_selected)


def execute_organization(src_var: tk.StringVar, dest_var: tk.StringVar, method_var: tk.StringVar,
                         logger: logging.Logger) -> None:
    source = src_var.get()
    destination = dest_var.get()
    method = method_var.get()

    if not source or not destination:
        messagebox.showwarning("تنبيه", "برجاء اختيار مجلد المصدر والهدف أولاً.")
        return

    try:
        organize_files(source, destination, method, logger)
        messagebox.showinfo("نجاح", "تم ترتيب الملفات بنجاح! راجع ملف organizer_master.log للتفاصيل.")
    except Exception as e:
        messagebox.showerror("خطأ", str(e))


def main_gui() -> None:
    logger = setup_logger()

    root = tk.Tk()
    root.title("Master File Organizer - By Abu Hasiba")
    root.geometry("450x350")
    root.eval('tk::PlaceWindow . center')

    src_var = tk.StringVar()
    dest_var = tk.StringVar()
    method_var = tk.StringVar(value="extension")

    tk.Label(root, text="Source Folder (مجلد المصدر):", font=("Arial", 10, "bold")).pack(pady=(10, 2))
    tk.Entry(root, textvariable=src_var, width=50, state='readonly').pack(pady=2)
    tk.Button(root, text="Browse...", command=lambda: browse_folder(src_var)).pack()

    tk.Label(root, text="Destination Folder (مجلد الهدف):", font=("Arial", 10, "bold")).pack(pady=(10, 2))
    tk.Entry(root, textvariable=dest_var, width=50, state='readonly').pack(pady=2)
    tk.Button(root, text="Browse...", command=lambda: browse_folder(dest_var)).pack()

    tk.Label(root, text="Organize By (طريقة الترتيب):", font=("Arial", 10, "bold")).pack(pady=(15, 5))
    tk.Radiobutton(root, text="By File Extension (بالامتداد)", variable=method_var, value="extension").pack()
    tk.Radiobutton(root, text="By Modification Date (بالتاريخ)", variable=method_var, value="date").pack()

    tk.Button(
        root,
        text="Start Organizing",
        bg="#0052cc",
        fg="white",
        font=("Arial", 12, "bold"),
        command=lambda: execute_organization(src_var, dest_var, method_var, logger)
    ).pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main_gui()