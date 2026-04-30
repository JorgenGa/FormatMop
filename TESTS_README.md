# Unit Tests for FormatMop

This project contains unit tests for the FormatMop v0.3 application.

## Test File Structure

### `test_utils.py`
Tests for the `utils.py` module:
- **TestCounter**: Counter class testing
  - `test_counter_initial_value` - check initial value (0)
  - `test_counter_increment` - check increment by 1
  - `test_counter_multiple_increments` - check multiple increments

- **TestExitall**: Exit function testing
  - `test_exitall_exits_on_yes` - check exit on selection '1'
  - `test_exitall_returns_on_no` - check return on selection '2'
  - `test_exitall_invalid_input_handling` - check invalid input handling
  - `test_exitall_value_error_handling` - check ValueError handling

### `test_select_extension.py`
Tests for the `select_extension.py` module:
- **TestSelectExtension**: Extension selection class testing
  - `test_select_only_one_basic` - select one extension without dot
  - `test_select_only_one_with_dot` - select extension with dot
  - `test_select_only_one_empty_then_valid` - handle empty input
  - `test_select_two_extensions` - select two extensions
  - `test_select_two_with_dots` - select two extensions with dots

### `test_actions.py`
Tests for the `actions.py` module:
- **TestActions**: Actions class testing
  - `test_actions_initialization` - check initialization
  - `test_del_certain_ext` - delete files of specific extension
  - `test_deduplicate_by_ext` - remove duplicates with numbers (1), (2)
  - `test_deduplicate_two_ext` - remove duplicates of two extensions
  - `test_deduplicate_two_ext_no_match` - when no paired files exist

- **TestActionsExceptions**: Exception handling testing
  - `test_del_certain_ext_os_error_handling` - OSError handling
  - `test_del_certain_ext_generic_exception_handling` - generic exception handling

## Running Tests

```bash
# Run all tests
pytest test_utils.py test_select_extension.py test_actions.py -v

# Or simply
pytest -v
```

## Requirements

To run the tests, you need:
- pytest
- loguru
- send2trash
- PyQt6 (optional, for GUI tests)

Install dependencies:
```bash
pip install -r requirements.txt
pip install pytest
```

## Statistics

Total tests: 19
- test_utils.py: 7 tests
- test_select_extension.py: 5 tests
- test_actions.py: 7 tests

All tests use mocking to isolate the tested code from the file system and external dependencies.
