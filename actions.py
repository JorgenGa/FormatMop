import os
from pathlib import Path
import send2trash
import re
from loguru import logger
from select_extension import SelectExtension
from utils import exitall
from utils import Counter

class Actions:
    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.selectextension = SelectExtension(folder_path)
        self.counter = Counter()

    # Delete particular extention
    def del_certain_ext(self):
        ext_to_delete = self.selectextension.select_only_one()
        for filename in os.listdir(self.folder_path):
            if filename.lower().endswith(ext_to_delete):
                path_obj = Path(self.folder_path, filename)
                try:
                    send2trash.send2trash(path_obj)
                    self.counter.increment()
                    print(f"{filename} Deleted")
                    logger.info(f"{filename} was deleted")
                except TrashPermissionError:
                    print(f"Error: Failed to move to trash {path_obj}")
                except OSError as e:
                    print(f"File system error when moving {path_obj}: {e}")
                except Exception as e:
                    print(f"Unexpected error when moving {path_obj}: {e}")
        logger.info(f"Total {self.counter.count} files deleted")
        print(f"{self.counter.count} files deleted in total")
        print("All deleted files are now in your trash bin")
    
    # Delete numbered duplicates like file(1).txt, file(2).txt       
    def deduplicate_by_ext(self):
        pattern = re.compile(r'\(\d+\)') 
        for filename in os.listdir(self.folder_path):
            if pattern.search(filename):
                path_obj = Path(self.folder_path, filename)
                try:
                    send2trash.send2trash(path_obj)
                    self.counter.increment()
                    print(f"{filename} Deleted")
                    logger.info(f"{filename} was deleted")
                except TrashPermissionError:
                    print(f"Error: Failed to move to trash {path_obj}")
                except OSError as e:
                    print(f"File system error when moving {path_obj}: {e}")
                except Exception as e:
                    print(f"Unexpected error when moving {path_obj}: {e}")
        logger.info(f"Total {self.counter.count} files deleted")
        print(f"{self.counter.count} files deleted in total")
        print("All deleted files are now in your trash bin")
    
    # Delete files of type X when type Y exists with same name       
    def deduplicate_two_ext(self):
        ext_to_delete, ext_to_save = self.selectextension.select_two()
        for filename in os.listdir(self.folder_path):
            if filename.lower().endswith(ext_to_delete):
                name_without_ext = os.path.splitext(filename)[0]            
                save_path = Path(self.folder_path, f"{name_without_ext}{ext_to_save}")
                if save_path.exists():
                    path_obj = Path(self.folder_path, filename)
                    try:
                        send2trash.send2trash(path_obj)
                        self.counter.increment()
                        print(f"{filename} Deleted")
                        logger.info(f"{filename} was deleted")
                    except TrashPermissionError:
                        print(f"Error: Failed to move to trash {path_obj}")
                    except OSError as e:
                        print(f"File system error when moving {path_obj}: {e}")
                    except Exception as e:
                        print(f"Unexpected error when moving {path_obj}: {e}")
        logger.info(f"Total {self.counter.count} files deleted")
        print(f"{self.counter.count} files deleted in total")
        print("All deleted files are now in your trash bin")