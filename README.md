# Real-Time File Manager & Organizer

A Python automation script that automatically organizes and categorizes files inside a target directory in real time based on their file extensions using the `watchdog` library.

## Key Features
* **Real-Time Monitoring**: Automatically detects new or finished downloads (`on_created` and `on_moved` events) and moves them immediately.
* **Initial Cleanup**: Organizes existing files in the target folder before starting the live watcher.
* **Automatic Categorization**: Dynamically creates destination subfolders (`Image`, `Documents`, `Archive`, `Program`, `Video`) based on file extensions.
* **Download-Safe**: Ignores temporary partial download extensions (`.tmp`, `.crdownload`, `.part`) so incomplete files are not moved prematurely.

## Project Structure
```text
project-automatisasi/
├── file_manager.py    # Main real-time folder watcher and file organizer
└── README.md          # Project documentation
```

## Supported Categories & Extensions
Files are automatically sorted into the following subfolders:

| Folder Name | Supported Extensions |
| :--- | :--- |
| **`Image`** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp` |
| **`Documents`** | `.pdf`, `.docx`, `.doc`, `.xlsx`, `.csv`, `.txt` |
| **`Archive`** | `.zip`, `.rar`, `.7z` |
| **`Program`** | `.exe`, `.msi` |
| **`Video`** | `.mp4`, `.mkv`, `.avi` |

## Prerequisites & Installation
Make sure **Python 3** is installed on your machine, then install the required `watchdog` dependency:

```bash
pip install watchdog
```

## Usage
1. Open a terminal and run the script:
   ```bash
   python file_manager.py
   ```
2. Enter the target folder path when prompted (without leading spaces):
   ```text
   Type Your Target Folder: C:\Users\TOSHIBA\Desktop\Ilmi\project automatisasi\uji
   ```
3. The script will immediately organize existing files in that directory and continue watching for new ones in real time. Press `Ctrl + C` to stop monitoring.

## Customization
To add new folder categories or file extensions, update the `self.categori` dictionary inside `file_manager.py`:

```python
self.categori = {
    "Image": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".xlsx", ".csv", ".txt"],
    "Audio": [".mp3", ".wav", ".flac"],  # Example custom category
}
```
