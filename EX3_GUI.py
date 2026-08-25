import tkinter as tk
from tkinter import filedialog, messagebox
from EX1 import organize_by_extension
from EX2 import organize_by_date


def browse_folder(path_var: tk.StringVar) -> None:

    folder_selected = filedialog.askdirectory()
    if folder_selected:
        path_var.set(folder_selected)


def run_organizer(src_var: tk.StringVar, dest_var: tk.StringVar, method_var: tk.StringVar) -> None:

    source = src_var.get()
    destination = dest_var.get()
    method = method_var.get()

    if not source or not destination:
        messagebox.showwarning("تحذير", "أرجوك اختار مجلد المصدر والهدف الأول!")
        return

    try:
        if method == "extension":
            organize_by_extension(source, destination)
        elif method == "date":
            organize_by_date(source, destination)

        messagebox.showinfo("نجاح", "تم ترتيب الملفات بنجاح يا بطل!")
    except Exception as e:
        messagebox.showerror("خطأ", f"حصل مشكلة: {e}")


def create_gui() -> None:
    root = tk.Tk()
    root.title("File Organizer - By Abu Hasiba")
    root.geometry("400x350")
    root.eval('tk::PlaceWindow . center')
    source_var = tk.StringVar()
    dest_var = tk.StringVar()
    method_var = tk.StringVar(value="extension")
    tk.Label(root, text="Source Folder (فولدر السورس كود ):").pack(pady=(10, 0))
    tk.Entry(root, textvariable=source_var, width=40, state='readonly').pack(pady=5)
    tk.Button(root, text="Browse...", command=lambda: browse_folder(source_var)).pack()

    tk.Label(root, text="Destination Folder (فولدر  الهدف):").pack(pady=(10, 0))
    tk.Entry(root, textvariable=dest_var, width=40, state='readonly').pack(pady=5)
    tk.Button(root, text="Browse...", command=lambda: browse_folder(dest_var)).pack()

    tk.Label(root, text="Organize by (طريقة الترتيب):").pack(pady=(15, 5))
    tk.Radiobutton(root, text="Extension (الامتداد)", variable=method_var, value="extension").pack()
    tk.Radiobutton(root, text="Date (التاريخ)", variable=method_var, value="date").pack()


    tk.Button(
        root,
        text="Organize Files",
        bg="green",
        fg="white",
        font=("Arial", 12, "bold"),
        command=lambda: run_organizer(source_var, dest_var, method_var)
    ).pack(pady=20)

    # تشغيل النافذة
    root.mainloop()


if __name__ == "__main__":
    create_gui()