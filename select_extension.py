from loguru import logger

class SelectExtension:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    # Extension selection
    def select_only_one(self):
        print("Write extension type, for example: mp3 or pdf")
        while True:
            first_extension = input("What extension to delete: ").strip()
            if not first_extension:  
                print("Extension cannot be empty. Please try again.")
                continue
            if not first_extension.startswith('.'):
                first_extension = '.' + first_extension
            logger.info(f"Deleted type was - {first_extension}")
            return first_extension  

    # Get two file extensions   
    def select_two(self):
        first = self.select_only_one()  
        while True:
            second_extension = input("What extension to save: ").strip()
            if not second_extension:  
                print("Extension cannot be empty. Please try again.")
                continue
            if not second_extension.startswith('.'):
                second_extension = '.' + second_extension
            logger.info(f"Saved type was - {second_extension}")
            return first, second_extension
