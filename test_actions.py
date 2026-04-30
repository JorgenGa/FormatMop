import pytest
import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import patch, MagicMock

# Tests for actions.py
class TestActions:
    """Tests for Actions class"""
    
    def setup_method(self):
        """Create temporary directory for tests"""
        self.temp_dir = tempfile.mkdtemp()
    
    def teardown_method(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_actions_initialization(self):
        """Check Actions initialization"""
        from actions import Actions
        actions = Actions(self.temp_dir)
        assert str(actions.folder_path) == self.temp_dir
        assert actions.counter.count == 0
    
    @patch('actions.send2trash.send2trash')
    @patch('actions.SelectExtension.select_only_one', return_value='.txt')
    def test_del_certain_ext(self, mock_select, mock_trash):
        """Check deletion of files with specific extension"""
        from actions import Actions
        
        # Create test files
        test_files = ['file1.txt', 'file2.txt', 'file3.mp3']
        for filename in test_files:
            Path(self.temp_dir, filename).touch()
        
        actions = Actions(self.temp_dir)
        actions.del_certain_ext()
        
        # Check that send2trash was called for .txt files
        assert mock_trash.call_count == 2
        assert actions.counter.count == 2
    
    @patch('actions.send2trash.send2trash')
    def test_deduplicate_by_ext(self, mock_trash):
        """Check removal of numbered duplicates"""
        from actions import Actions
        
        # Create test files with duplicates
        test_files = ['file.txt', 'file(1).txt', 'file(2).txt', 'other.mp3']
        for filename in test_files:
            Path(self.temp_dir, filename).touch()
        
        actions = Actions(self.temp_dir)
        actions.deduplicate_by_ext()
        
        # Check that files with (1), (2) were deleted
        assert mock_trash.call_count == 2
        assert actions.counter.count == 2
    
    @patch('actions.send2trash.send2trash')
    @patch('actions.SelectExtension.select_two', return_value=('.mp3', '.wav'))
    def test_deduplicate_two_ext(self, mock_select, mock_trash):
        """Check removal of duplicates across two extensions"""
        from actions import Actions
        
        # Create test files
        test_files = ['song.mp3', 'song.wav', 'track.mp3', 'track.flac']
        for filename in test_files:
            Path(self.temp_dir, filename).touch()
        
        actions = Actions(self.temp_dir)
        actions.deduplicate_two_ext()
        
        # song.mp3 should be deleted (since song.wav exists)
        assert mock_trash.call_count == 1
        assert actions.counter.count == 1
    
    @patch('actions.send2trash.send2trash')
    @patch('actions.SelectExtension.select_two', return_value=('.mp3', '.wav'))
    def test_deduplicate_two_ext_no_match(self, mock_select, mock_trash):
        """Check when no paired files exist"""
        from actions import Actions
        
        # Create test files without pairs
        test_files = ['song1.mp3', 'song2.mp3', 'track.wav']
        for filename in test_files:
            Path(self.temp_dir, filename).touch()
        
        actions = Actions(self.temp_dir)
        actions.deduplicate_two_ext()
        
        # Nothing should be deleted
        assert mock_trash.call_count == 0
        assert actions.counter.count == 0


class TestActionsExceptions:
    """Tests for exception handling in Actions"""
    
    def setup_method(self):
        """Create temporary directory for tests"""
        self.temp_dir = tempfile.mkdtemp()
    
    def teardown_method(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    @patch('actions.send2trash.send2trash', side_effect=OSError("Test OS error"))
    @patch('actions.SelectExtension.select_only_one', return_value='.txt')
    def test_del_certain_ext_os_error_handling(self, mock_select, mock_trash):
        """Check OSError handling during deletion"""
        from actions import Actions
        
        # Create test file
        Path(self.temp_dir, 'test.txt').touch()
        
        actions = Actions(self.temp_dir)
        # Should not raise exception
        actions.del_certain_ext()
        
        # Counter should not increase
        assert actions.counter.count == 0
    
    @patch('actions.send2trash.send2trash', side_effect=Exception("Test error"))
    @patch('actions.SelectExtension.select_only_one', return_value='.txt')
    def test_del_certain_ext_generic_exception_handling(self, mock_select, mock_trash):
        """Check generic exception handling during deletion"""
        from actions import Actions
        
        # Create test file
        Path(self.temp_dir, 'test.txt').touch()
        
        actions = Actions(self.temp_dir)
        # Should not raise exception
        actions.del_certain_ext()
        
        # Counter should not increase
        assert actions.counter.count == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
