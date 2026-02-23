# app/config.py

DEFAULT_COMPUTER_LENGTH = 18
MIN_USER_LENGTH = 12
MAX_LENGTH = 128

# Avoid characters that can be confusing in some fonts.
AMBIGUOUS_CHARS = set("O0Il1")

LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"

# A reasonable set of symbols for passwords (you can adjust it).
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>/?"

# Simple pattern checks
COMMON_SEQUENCES = [
    "0123", "1234", "2345", "3456", "4567", "5678", "6789",
    "abcd", "bcde", "cdef", "defg", "efgh", "fghi", "ghij",
    "qwer", "asdf", "zxcv",
]