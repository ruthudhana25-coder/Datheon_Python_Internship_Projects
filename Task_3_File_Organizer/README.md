
 Automated File Organizer & Cleanup Utility

 1. Project Overview

The Automated File Organizer is a Python-based desktop automation utility developed as part of the Datheon Python Programming Internship.

The application automatically organizes files from a selected directory into separate folders based on their file extensions. It reduces manual file management and keeps directories organized.

 2. Project Objectives

- Automatically identify file extensions.
- Categorize files based on their types.
- Create destination folders dynamically.
- Move files into appropriate folders.
- Handle duplicate filenames.
- Handle permission errors and file operation exceptions.
- Generate an execution summary.

 3. Features

- Automatic file detection using Python.
- Extension-based file classification.
- Dynamic folder creation.
- Automatic file movement.
- Duplicate filename protection.
- Unknown file handling through an Others folder.
- Permission and operating system error handling.
- Execution summary with moved, skipped and failed file counts.

 4. File Categories

| File Extensions | Destination Folder |
|---|---|
| .pdf, .docx, .txt | Documents |
| .jpg, .jpeg, .png | Images |
| .mp4, .avi, .mkv | Videos |
| .zip, .rar, .7z | Archives |
| .py, .html, .js | Code |
| Other extensions | Others |

 5. Technologies Used

- Python 3
- Visual Studio Code

 Python Libraries

- os – Directory inspection and file access.
- shutil – File movement operations.
- pathlib – File path and extension handling.

 6. Project Structure

```text
Task_3_File_Organizer/
│
├── organizer.py
│
└── test_files/
    │
    ├── Documents/
    ├── Images/
    ├── Videos/
    ├── Archives/
    ├── Code/
    └── Others/
```

 7. How to Run the Project

1. Install Python 3.
2. Open the project folder in Visual Studio Code.
3. Place the files to be organized inside the test_files folder.
4. Open the VS Code terminal.
5. Execute the following command:

```bash
python organizer.py
```

 8. Sample Execution Output

```text
Starting File Organizer...

Moved: report.pdf -> Documents
Moved: photo.jpg -> Images
Moved: video.mp4 -> Videos
Moved: script.py -> Code
Moved: backup.zip -> Archives

================================
       FILE ORGANIZER REPORT
================================

Total files relocated: 5
Total files skipped: 0
Total errors: 0

File organization completed!
================================
```



9. Error Handling

The application uses exception handling to manage:

- Permission errors.
- File system errors.
- Duplicate destination filenames.

Existing destination files are skipped to prevent accidental overwriting.

 10. Expected Outcome

A functional Python automation utility that organizes files into appropriate folders based on their extensions and provides an execution summary.

 11. Internship Details

Program: Datheon Python Programming Internship

Project: Task 3 – Automated File Organizer & Cleanup Utility

Language: Python
