from pathlib import Path
from actions import Actions
from select_extension import SelectExtension
from utils import exitall
from loguru import logger

# CLI VERSION

print("""FormatMop v0.3
Initial Release
CLI Version
""")

def about():
    print(40 * "=")
    print("""FormatMop v0.3 is a specialized program 
that allows you to delete duplicate files based on their extensions.
Its primary purpose is to remove duplicate music files
of different formats that share the same name. 
However, you are free to use it for any files and formats. 
The program compares file names, not hash values. 
All deleted files are sent to the Recycle Bin, 
so you can easily restore them. 
Additionally, an out.log file is created in the program’s folder, 
where you can view a history of deleted files.
_____
You are granted the right to use and make an unlimited number
of copies of this application.
This application is provided "as is". 
The author makes no warranties, express or implied. 
The author shall not be liable for any data loss, 
damages, loss of profits, or any other kind of loss 
resulting from the use or inability to use this application.""")
    print(40 * "=")

def select_folder():
    while True:
        try:
            folder_path_str = input("Add path to folder: ")
            folder_path = Path(folder_path_str)
            if folder_path_str.lower() == 'q': 
                exitall()
            if folder_path.exists():
                logger.info(f"{folder_path} was chosen")
                return folder_path
            else:
                print("Folder does not exist")
        except (KeyboardInterrupt, EOFError):
            exitall()

# Facade. Main menu with options
def menu_actions():
    # Outer loop - for folder reselection
    while True: 
        folder_path = select_folder() 
        while True:  
            menu_choice = input("""Select an option:
1 - Delete all files with specific extension
2 - Delete duplicate files (single file type with (1), (2) etc. in name)
3 - Delete duplicate files (two file types)
4 - Back to folder selection
5 - About
6 - Exit
> """)
            actions = Actions(folder_path)  
            match menu_choice:
                case "1":actions.del_certain_ext()
                case "2":actions.deduplicate_by_ext()
                case "3":actions.deduplicate_two_ext()
                case "4":break  
                case "5":about()
                case "6":exitall()
                case _:print("Invalid choice")

if __name__ == "__main__":
    menu_actions()