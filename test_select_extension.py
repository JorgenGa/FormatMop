import pytest
import os
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock

# Tests for select_extension.py
class TestSelectExtension:
    """Tests for SelectExtension class"""
    
    def setup_method(self):
        """Create temporary directory for tests"""
        self.temp_dir = tempfile.mkdtemp()
    
    def teardown_method(self):
        """Clean up temporary directory"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_select_only_one_basic(self):
        """Check selection of one extension"""
        from select_extension import SelectExtension
        selector = SelectExtension(self.temp_dir)
        
        with patch('builtins.input', return_value='mp3'):
            result = selector.select_only_one()
            assert result == '.mp3'
    
    def test_select_only_one_with_dot(self):
        """Check selection of extension with dot"""
        from select_extension import SelectExtension
        selector = SelectExtension(self.temp_dir)
        
        with patch('builtins.input', return_value='.pdf'):
            result = selector.select_only_one()
            assert result == '.pdf'
    
    def test_select_only_one_empty_then_valid(self):
        """Check handling of empty input"""
        from select_extension import SelectExtension
        selector = SelectExtension(self.temp_dir)
        
        with patch('builtins.input', side_effect=['', 'txt']):
            result = selector.select_only_one()
            assert result == '.txt'
    
    def test_select_two_extensions(self):
        """Check selection of two extensions"""
        from select_extension import SelectExtension
        selector = SelectExtension(self.temp_dir)
        
        with patch('builtins.input', side_effect=['mp3', 'wav']):
            del_ext, save_ext = selector.select_two()
            assert del_ext == '.mp3'
            assert save_ext == '.wav'
    
    def test_select_two_with_dots(self):
        """Check selection of two extensions with dots"""
        from select_extension import SelectExtension
        selector = SelectExtension(self.temp_dir)
        
        with patch('builtins.input', side_effect=['.jpg', '.png']):
            del_ext, save_ext = selector.select_two()
            assert del_ext == '.jpg'
            assert save_ext == '.png'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
