# File Organizer Project

A comprehensive, Python-based file management utility designed to organize files efficiently. This project was built incrementally through a series of exercises, culminating in a robust GUI application with logging and error handling.

## 🚀 Features & Exercises Breakdown

### Exercise 1: Organize by Extension (`exercise1_extension.py`)
**Goal:** Move files from a source folder to a destination folder, categorized by their file extensions.
* **How it works:** Uses the `pathlib` library to iterate through the source directory. It extracts each file's suffix (extension) and creates a corresponding subdirectory in the destination folder. Files without extensions are placed in an `others` folder. `shutil.move` is used for the transfer.

### Exercise 2: Organize by Modification Date (`exercise2_date.py`)
**Goal:** Organize files based on their last modification date.
* **How it works:** Utilizes the `datetime` module and `item.stat().st_mtime` to retrieve the timestamp of each file. It formats this timestamp into a `YYYY-MM` string (e.g., `2026-08`) and routes the files into directories named after these date groups.

### Exercise 3: User-Friendly GUI (`exercise3_gui.py`)
**Goal:** Add a Tkinter Graphical User Interface for easy interaction.
* **How it works:** Implements `tkinter` to provide a clean window where users can browse and select source and destination directories. It includes radio buttons to choose the organization method (by Extension or by Date) and triggers the core logic without requiring manual code changes.

### Exercise 4: Action Logging & Error Handling (`exercise4_logging.py`)
**Goal:** Record actions and safely handle missing or locked files.
* **How it works:** Integrates Python's built-in `logging` module to generate an `organizer_master.log` file. It records every successful move, warnings for missing files, and errors for permission denials (`PermissionError`), ensuring the script doesn't crash unexpectedly.

### Exercise 5: The Master Organizer (`exercise5_main.py`)
**Goal:** Combine all organizer types (type, date, GUI, logging, automation) into a single, cohesive application.
* **How it works:** The final, refactored version of the project. It separates concerns into clear functions: Logger setup, Core Organization Logic, and GUI rendering. It acts as the final executable application integrating all previous concepts.

## 🛠️ How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/USERNAME/YOUR_REPOSITORY.git
   cd YOUR_REPOSITORY
   ```
2. **Run the Master Application:**
   No external dependencies are required. Simply run the main script using Python:
   ```bash
   python exercise5_main.py
   ```
3. **Using the App:**
   * Click **Browse** to select your `Source` and `Destination` folders.
   * Select your preferred organization method (Extension or Date).
   * Click **Start Organizing**.
   * Check the generated `organizer_master.log` file for a detailed execution report.

## 💻 Technologies Used
* **Python 3.14** (Standard Library)
* `pathlib` (Path manipulation)
* `shutil` (File operations)
* `tkinter` (GUI)
* `logging` (Event tracking)
* `datetime` (Time formatting)