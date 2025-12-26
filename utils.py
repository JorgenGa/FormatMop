import sys
from loguru import logger

# logger. 3 files, 10mb max size
logger.add(
    "logs/out.log", 
    rotation="10 MB", 
    retention= 3, 
    backtrace=False, 
    diagnose=False
)

def exitall():
    print("Close the program?\n1 - Yes\n2 - No")
    while True:
        try:
            yes_or_no = int(input())
            match yes_or_no:
                case 1:sys.exit()
                case 2:return
                case _:print("Please select '1' or '2'")
        except ValueError:
            print("Please select '1' or '2'")

class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1