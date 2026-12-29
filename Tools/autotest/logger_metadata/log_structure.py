"""
AP_FLAKE8_CLEAN
"""

import re


def strip_line_comments(text):
    """Keep quoted log fields intact. Two '/' multipliers can look like a comment."""
    # A double quote inside a character literal or inline block comment is not a string delimiter.
    literals = r"""("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)'|/\*.*?\*/)"""
    return re.sub(literals + r'|//.*', r'\1', text)
