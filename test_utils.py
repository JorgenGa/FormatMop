import pytest
import sys
from io import StringIO
from unittest.mock import patch, MagicMock

# Tests for utils.py
class TestCounter:
    """Tests for Counter class"""
    
    def test_counter_initial_value(self):
        """Check initial counter value"""
        from utils import Counter
        counter = Counter()
        assert counter.count == 0
    
    def test_counter_increment(self):
        """Check counter increment"""
        from utils import Counter
        counter = Counter()
        counter.increment()
        assert counter.count == 1
        
    def test_counter_multiple_increments(self):
        """Check multiple counter increments"""
        from utils import Counter
        counter = Counter()
        for _ in range(5):
            counter.increment()
        assert counter.count == 5


class TestExitall:
    """Tests for exitall function"""
    
    @patch('utils.sys.exit')
    @patch('builtins.input', side_effect=['1'])
    def test_exitall_exits_on_yes(self, mock_input, mock_exit):
        """Check exit on selection '1'"""
        from utils import exitall
        try:
            exitall()
        except StopIteration:
            pass  # Expected behavior after sys.exit
        mock_exit.assert_called_once()
    
    @patch('utils.sys.exit')
    @patch('builtins.input', side_effect=['2'])
    def test_exitall_returns_on_no(self, mock_input, mock_exit):
        """Check return on selection '2'"""
        from utils import exitall
        exitall()
        mock_exit.assert_not_called()
    
    @patch('utils.sys.exit')
    @patch('builtins.input', side_effect=['invalid', '3', '1'])
    def test_exitall_invalid_input_handling(self, mock_input, mock_exit):
        """Check invalid input handling"""
        from utils import exitall
        try:
            exitall()
        except StopIteration:
            pass  # Expected behavior after sys.exit
        assert mock_input.call_count == 4  # invalid, 3, 1 + initial prompt
        mock_exit.assert_called_once()
    
    @patch('utils.sys.exit')
    @patch('builtins.input', side_effect=['abc', '1'])
    def test_exitall_value_error_handling(self, mock_input, mock_exit):
        """Check ValueError handling"""
        from utils import exitall
        try:
            exitall()
        except StopIteration:
            pass  # Expected behavior after sys.exit
        mock_exit.assert_called_once()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
