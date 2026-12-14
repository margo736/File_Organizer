import os
import time
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class File_Manager(FileSystemEventHandler):
    def __init__(self, path):
        self.folder_target = path
        self.categori = {
            "Image": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
            "Documents": [".pdf", ".docx", ".doc", ".xlsx", ".csv", ".txt"],
            "Archive": [".zip", ".rar", ".7z"],
            "Program": [".exe", ".msi"],
            "Video": [".mp4", ".mkv", ".avi"]
        }

    def manage(self, path_file):
        if os.path.isdir(path_file) or path_file.endswith((".tmp", ".crdownload", ".part")):
            return

        file_name = os.path.basename(path_file)
        ekstention = os.path.splitext(file_name)[1].lower()

        for folder_name, ekstention_list in self.categori.items():
            if ekstention in ekstention_list:
                destination_folder = os.path.join(self.folder_target, folder_name)
                os.makedirs(destination_folder, exist_ok=True)
                destination_path = os.path.join(destination_folder, file_name)

                time.sleep(1)

                try:
                    if os.path.exists(path_file):
                        shutil.move(path_file, destination_path)
                except Exception as e:
                    print(f"[Failed] {file_name}: {e}")
                break

    def on_created(self, event):
        self.manage(event.src_path)

    def on_moved(self, event):
        self.manage(event.dest_path)

if __name__=="__main__":
    user_input = input("Type Your Target Folder: ").strip().strip('"')
    if not os.path.isdir(user_input):
        print(f"Error: Folder not found -> {user_input}")
        exit()
        
    manager = File_Manager(user_input)
    
    for item in os.listdir(user_input):
        manager.manage(os.path.join(user_input, item))

    observer = Observer()
    observer.schedule(manager, path=user_input, recursive=False)
    observer.start()

    print(f"Monitor in Real Time: {user_input}")
    print("press Ctrl+C to stop...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nMonitor has been stoped.")
    observer.join()

