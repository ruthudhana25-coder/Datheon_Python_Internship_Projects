
import os
import shutil
from pathlib import Path

# ==========================================
# STEP 1: SELECT SOURCE FOLDER
# ==========================================

source_folder = Path("test_files")

# Check whether source folder exists
if not source_folder.exists() or not source_folder.is_dir():
    print("Error: Source folder does not exist!")
    raise SystemExit


# ==========================================
# STEP 2: DEFINE FILE CATEGORIES
# ==========================================

file_categories = {

    # Documents
    ".pdf": "Documents",
    ".docx": "Documents",
    ".doc": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    ".pptx": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",

    # Videos
    ".mp4": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",

    # Code
    ".py": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code",
    ".json": "Code"
}


# ==========================================
# STEP 3: INITIALIZE COUNTERS
# ==========================================

total_moved = 0
total_skipped = 0
total_errors = 0


# ==========================================
# STEP 4: READ FILES FROM SOURCE FOLDER
# ==========================================

print("\nStarting File Organizer...")
print("--------------------------------")

try:

    for file in os.scandir(source_folder):

        # Process files only, not directories
        if not file.is_file():
            continue

        file_path = Path(file.path)

        # Identify file extension
        extension = file_path.suffix.lower()

        # Find the appropriate category
        category = file_categories.get(extension, "Others")

        # ==================================
        # STEP 5: CREATE CATEGORY FOLDER
        # ==================================

        destination_folder = source_folder / category

        try:
            destination_folder.mkdir(exist_ok=True)

        except PermissionError:
            print("Permission denied creating folder:", category)
            total_errors += 1
            continue

        except OSError as error:
            print("Folder creation failed:", error)
            total_errors += 1
            continue

        # ==================================
        # STEP 6: PREVENT DUPLICATE FILES
        # ==================================

        destination = destination_folder / file.name

        if destination.exists():
            print("Duplicate file skipped:", file.name)
            total_skipped += 1
            continue

        # ==================================
        # STEP 7: MOVE FILE SAFELY
        # ==================================

        try:

            shutil.move(str(file_path), str(destination))

            print("Moved:", file.name, "->", category)

            total_moved += 1

        except PermissionError:

            print("Permission denied:", file.name)
            total_errors += 1

        except OSError as error:

            print("Unable to move:", file.name)
            print("Reason:", error)
            total_errors += 1


except PermissionError:

    print("Permission denied while accessing source folder.")
    total_errors += 1

except OSError as error:

    print("Unable to read source folder:", error)
    total_errors += 1


# ==========================================
# STEP 8: DISPLAY EXECUTION SUMMARY
# ==========================================

print("\n================================")
print("       FILE ORGANIZER REPORT")
print("================================")

print("Total files relocated :", total_moved)
print("Total files skipped   :", total_skipped)
print("Total errors          :", total_errors)

print("--------------------------------")
print("File organization completed!")
print("================================")
