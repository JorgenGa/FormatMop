# FormatMop
### v0.3 Initial Release

**FormatMop** is a music deduplicator 
that allows you to delete duplicate files based on their extensions.
**Its primary purpose is to remove duplicate music files
of different formats that share the same name.**

However, you are free to use it for any files and formats. 
The program compares **file names, not hash values.** 
All deleted files are sent to the Recycle Bin, 
so you can easily restore them. 
Additionally, an out.log file is created in the program’s folder, 
where you can view a history of deleted files.
***

## Features:

- Delete all files with a given extension
- Remove numbered duplicates like `file(1).mp3`
- Keep `.flac`, delete `.mp3` if same name exists or vice verca
- GUI + CLI versions
- Safe deletion via Recycle Bin
- Logging to `logs/out.log`

Also, in the 'Test data' folder, you can find examples of duplicates for testing all three methods of deduplication.
***

## Setup 
Required Python version: 3.10 or higher

To run the application, first install the required libraries:

```bash
pip install -r requirements.txt
```

Requirements contains:

- PyQt6>=6.0
- loguru>=0.6
- send2trash>=1.8

***
There is a **CLI** version (main.py) and a **GUI** version (main_gui.py) built with PyQt.

### **GUI** Version:

![GUI](screenshots/GUI.png)

### **CLI** Version:

![CLI](screenshots/CLI_Delete.png)
***
## License
This project is licensed under the MIT License
***
<a target="_blank" href="https://icons8.com/icon/ZzkynMqsJgaD/mop">Mop</a> icon for GUI by <a target="_blank" href="https://icons8.com">Icons8</a>