## TC-AGENT-010: Code Generation with Tests

### User Prompt:
```
Write a Python function to find the longest word in a string, then write a test that:
1. Tests the basic case
2. Tests with special characters
3. Tests with an empty string (edge case)

Include the function code and pytest-style test code.

### Agent Response:
Here’s a clean, minimal example of both the function and the pytest tests you requested.
```
# longest_word.py
import re

def find_longest_word(text: str) -> str:
    """
    Returns the longest word in a string.
    Words are sequences of letters or digits.
    Returns an empty string if no words are found.
    """
    words = re.findall(r'\w+', text)
    if not words:
        return ''
    return max(words, key=len)```

pytest tests
```
# test_longest_word.py
from longest_word import find_longest_word

def test_basic_case():
    assert find_longest_word('The quick brown fox jumps over the lazy dog') == 'jumps'

def test_with_special_characters():
    assert find_longest_word('Hello!!! world123 -- pythonic? yes!') == 'world123'

def test_empty_string():
    assert find_longest_word('') == ''
```
✅ Notes:

The regex \w+ captures alphanumeric sequences, ignoring punctuation.

The edge case returns an empty string if there are no words.

Tests follow the standard pytest naming and assertion style.