import sys
import os 
from pathlib import Path
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QPushButton, QLabel, QLineEdit, 
                            QTextEdit, QGroupBox, QMessageBox, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal, QThread, pyqtSlot
from PyQt6.QtGui import QFont, QPalette, QColor, QIcon 
from actions import Actions
from utils import exitall as utils_exitall
from loguru import logger

# UI VERSION

class WorkerThread(QThread):
    operation_completed = pyqtSignal(str)
    operation_started = pyqtSignal(str)
    
    def __init__(self, action_func, *args):
        super().__init__()
        self.action_func = action_func
        self.args = args
    
    def run(self):
        try:
            self.action_func(*self.args)
            self.operation_completed.emit("Success!")
        except Exception as e:
            self.operation_completed.emit(f"error: {str(e)}")

class AboutDialog(QMessageBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About")
        self.setTextFormat(Qt.TextFormat.RichText)
        about_text = """
        <b>FormatMop v0.3</b>
        Specialized program 
        that allows you to delete duplicate files based on their extensions.
        Its primary purpose is to remove duplicate music files
        of different formats that share the same name. 
        However, you are free to use it for any files and formats. 
        The program compares file names, not hash values. 
        All deleted files are sent to the Recycle Bin, 
        so you can easily restore them. 
        Additionally, an out.log file is created in the program’s folder, 
        where you can view a history of deleted files.
        You are granted the right to use and make an unlimited number
        of copies of this application.
        This application is provided "as is". 
        The author makes no warranties, express or implied. 
        The author shall not be liable for any data loss, 
        damages, loss of profits, or any other kind of loss 
        resulting from the use or inability to use this application.
        """
        self.setText(about_text)
        self.setStandardButtons(QMessageBox.StandardButton.Ok)

class FormatMopGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.folder_path = None
        self.actions = None
        self.worker_thread = None
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("FormatMop v0.3")
        self.setGeometry(100, 100, 700, 500)
        
        # cental
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # main layout
        main_layout = QVBoxLayout(central_widget)
        
        # title
        title_label = QLabel("FormatMop v0.3")
        title_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)

        description_label = QLabel("File Duplicate Cleaner")
        description_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(description_label)
        
        subtitle_label = QLabel("Initial Release")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(subtitle_label)

        # separator
        main_layout.addSpacing(10)
        
        # path
        path_group = QGroupBox("Select Folder")
        path_layout = QVBoxLayout()
        
        path_input_layout = QHBoxLayout()
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Just click 'Browse' and select folder")
        path_input_layout.addWidget(self.path_input)
        
        self.browse_button = QPushButton("Browse")
        self.browse_button.clicked.connect(self.browse_folder)
        path_input_layout.addWidget(self.browse_button)
        
        path_layout.addLayout(path_input_layout)
        
        self.path_status_label = QLabel("Folder not selected")
        self.path_status_label.setStyleSheet("color: gray;")
        path_layout.addWidget(self.path_status_label)
        
        self.select_path_button = QPushButton("Select this folder")
        self.select_path_button.clicked.connect(self.select_folder)
        self.select_path_button.setEnabled(False)
        path_layout.addWidget(self.select_path_button)
        
        path_group.setLayout(path_layout)
        main_layout.addWidget(path_group)
        
        # actions 
        self.operations_group = QGroupBox("Actions")
        operations_layout = QVBoxLayout()
        
        # buttons
        self.del_ext_button = QPushButton("Delete all files with specific extension")
        self.del_ext_button.clicked.connect(self.del_certain_ext)
        operations_layout.addWidget(self.del_ext_button)
        
        self.dedup_single_button = QPushButton("Delete duplicate files (single file type with (1), (2) etc. in name)")
        self.dedup_single_button.clicked.connect(self.deduplicate_by_ext)
        operations_layout.addWidget(self.dedup_single_button)
        
        self.dedup_two_ext_button = QPushButton("Delete duplicate files (two file types)")
        self.dedup_two_ext_button.clicked.connect(self.deduplicate_two_ext)
        operations_layout.addWidget(self.dedup_two_ext_button)
        
        menu_layout = QHBoxLayout()
        
        self.back_button = QPushButton("Back to folder selection")
        self.back_button.clicked.connect(self.back_to_folder_selection)
        menu_layout.addWidget(self.back_button)
        
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.show_about)
        menu_layout.addWidget(self.about_button)
        
        self.exit_button = QPushButton("Exit")
        self.exit_button.clicked.connect(self.exit_program)
        menu_layout.addWidget(self.exit_button)
        
        operations_layout.addLayout(menu_layout)
        
        self.operations_group.setLayout(operations_layout)
        self.operations_group.setVisible(False)
        main_layout.addWidget(self.operations_group)
        
        # logs
        log_group = QGroupBox("Logs")
        log_layout = QVBoxLayout()
        
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setMaximumHeight(200)
        log_layout.addWidget(self.log_output)
        
        log_group.setLayout(log_layout)
        main_layout.addWidget(log_group)
        
        # statusbar
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")
        main_layout.addWidget(self.status_label)
        
        # log capture
        self.setup_log_capture()
        
    def setup_log_capture(self):
        import io
        from contextlib import redirect_stdout, redirect_stderr
        
        class LogCapture:
            def __init__(self, callback):
                self.callback = callback
                
            def write(self, text):
                if text.strip():
                    self.callback(text)
                    
            def flush(self):
                pass
        
        self.stdout_capture = LogCapture(self.append_to_log)
        self.stderr_capture = LogCapture(self.append_to_log)
        
    def append_to_log(self, text):
        self.log_output.append(text.strip())
        
    def browse_folder(self):
        from PyQt6.QtWidgets import QFileDialog
        folder = QFileDialog.getExistingDirectory(self, "Select folder")
        if folder:
            self.path_input.setText(folder)
            self.check_folder_exists()
            
    def check_folder_exists(self):
        path = self.path_input.text().strip()
        if path:
            folder_path = Path(path)
            if folder_path.exists():
                self.path_status_label.setText(f"Folder exists: {path}")
                self.path_status_label.setStyleSheet("color: green;")
                self.select_path_button.setEnabled(True)
            else:
                self.path_status_label.setText("Folder not found")
                self.path_status_label.setStyleSheet("color: red;")
                self.select_path_button.setEnabled(False)
                
    def select_folder(self):
        path = self.path_input.text().strip()
        if path:
            folder_path = Path(path)
            if folder_path.exists():
                self.folder_path = folder_path
                self.actions = Actions(folder_path)
                self.operations_group.setVisible(True)
                self.status_label.setText(f"Current folder: {path}")
                logger.info(f"{folder_path} was chosen")
                self.append_to_log(f"Folder: {folder_path}")
                
    def back_to_folder_selection(self):
        self.operations_group.setVisible(False)
        self.folder_path = None
        self.actions = None
        self.status_label.setText("Select a folder")
        self.append_to_log("Back to folder selection")
        
    def show_about(self):
        dialog = AboutDialog(self)
        dialog.exec()
        
    def exit_program(self):
        reply = QMessageBox.question(
            self, 'Confirmation',
            'Are you sure you want to exit?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            import sys
            sys.exit()
            
    def run_in_thread(self, action_func, *args):
        if self.worker_thread and self.worker_thread.isRunning():
            QMessageBox.warning(self, 'Wait', 'Operation in progress...')
            return
            
        self.worker_thread = WorkerThread(action_func, *args)
        self.worker_thread.operation_started.connect(self.on_operation_started)
        self.worker_thread.operation_completed.connect(self.on_operation_completed)
        self.worker_thread.start()
        
    def on_operation_started(self, message):
        self.status_label.setText(message)
        
    @pyqtSlot(str)
    def on_operation_completed(self, message):
        self.status_label.setText(message)
        self.append_to_log(message)
        
    def del_certain_ext(self):
        if not self.actions:
            QMessageBox.warning(self, 'Error', 'No folder selected')
            return
            
        from PyQt6.QtWidgets import QInputDialog
        
        ext, ok = QInputDialog.getText(
            self, "Remove Extension",
            "Enter the extension to remove (e.g., mp3 or pdf):")

        if ok and ext:
            import io
            from contextlib import redirect_stdout, redirect_stderr
            
            input_buffer = io.StringIO(ext + "\n")
            
            import builtins
            original_input = builtins.input
            
            def mock_input(prompt=""):
                self.append_to_log(prompt)
                value = input_buffer.readline().strip()
                if not value and input_buffer.tell() == 0:
                    return original_input(prompt)
                return value
            
            try:
                builtins.input = mock_input
                
                self.append_to_log(f"Deleting files with extension: {ext}")
                self.status_label.setText("Deleting in progress...")
                QApplication.processEvents()  # Update GUI

                self.actions.del_certain_ext()

                self.status_label.setText("Operation completed")
                self.append_to_log("Deletion finished")
               
            finally:
                builtins.input = original_input
                
    def deduplicate_by_ext(self):
        if not self.actions:
            QMessageBox.warning(self, "Error", "Please select a folder first")
            return
            
        self.append_to_log("Removing numbered duplicates...")
        self.status_label.setText("Deleting duplicates...")
        QApplication.processEvents()  # Update GUI
        
        # Run operation
        self.run_in_thread(self.actions.deduplicate_by_ext)
        
    def deduplicate_two_ext(self):
        """Remove duplicates between two different extensions"""
        if not self.actions:
            QMessageBox.warning(self, "Error", "Please select a folder first")
            return
            
        from PyQt6.QtWidgets import QInputDialog
        
        # Get first extension
        ext1, ok1 = QInputDialog.getText(
            self, "First Extension",
            "Extension to REMOVE (e.g., txt):"
        )
        
        if not ok1 or not ext1:
            return
            
        # Get second extension
        ext2, ok2 = QInputDialog.getText(
            self, "Second Extension",
            "Extension to KEEP (e.g., pdf):"
        )
        
        if not ok2 or not ext2:
            return
            
        # Mocking input via standard input
        import io
        import builtins
        
        input_buffer = io.StringIO(f"{ext1}\n{ext2}\n")
        original_input = builtins.input
        
        def mock_input(prompt=""):
            self.append_to_log(prompt)
            value = input_buffer.readline().strip()
            if not value and input_buffer.tell() == 0:
                return original_input(prompt)
            return value
        
        try:
            builtins.input = mock_input
            
            self.append_to_log(f"Deduplication: removing {ext1}, keeping {ext2}")
            self.status_label.setText("Deleting duplicates...")
            QApplication.processEvents()  # Update GUI
            
            self.actions.deduplicate_two_ext()
            
            self.status_label.setText("Operation completed")
            self.append_to_log("Deduplication finished")
            
        finally:
            builtins.input = original_input

def main():
    app = QApplication(sys.argv)
    
    # Style setup
    app.setStyle("Fusion")

    app.setWindowIcon(QIcon("formatmop.ico"))
    
    window = FormatMopGUI()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

