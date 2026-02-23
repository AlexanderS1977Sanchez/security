# app/validator.py
from __future__ import annotations

import re

from .config import COMMON_SEQUENCES
from .policy import PasswordPolicy
from .generator import build_pool


def _has_lower(s: str) -> bool:
    return any("a" <= ch <= "z" for ch in s)

def _has_upper(s: str) -> bool:
    return any("A" <= ch <= "Z" for ch in s)

def _has_digit(s: str) -> bool:
    return any(ch.isdigit() for ch in s)

def _has_symbol(s: str) -> bool:
    # "symbol" here means not alnum
    return any(not ch.isalnum() for ch in s)

def _max_consecutive_repeats(s: str) -> int:
    if not s:
        return 0
    max_run = 1
    run = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            run += 1
            max_run = max(max_run, run)
        else:
            run = 1
    return max_run

def _contains_common_sequence(s: str) -> bool:
    s_low = s.lower()
    for seq in COMMON_SEQUENCES:
        if seq in s_low:
            return True
    return False

def _looks_like_date(s: str) -> bool:
    # Rough check for dates like 1999, 2024, 12/05, 05-12, etc.
    if re.search(r"\b(19\d{2}|20\d{2})\b", s):
        return True
    if re.search(r"\b\d{1,2}[/-]\d{1,2}\b", s):
        return True
    return False


def validate(password: str, policy: PasswordPolicy) -> list[str]:
    errors: list[str] = []

    if len(password) < policy.length:
        # note: we validate against policy length requested
        errors.append(f"Password is shorter than the required length ({policy.length}).")

    pools = build_pool(policy)
    # If a pool is selected, require at least one char from it
    if policy.use_lower and not _has_lower(password):
        errors.append("Missing at least one lowercase letter.")
    if policy.use_upper and not _has_upper(password):
        errors.append("Missing at least one uppercase letter.")
    if policy.use_digits and not _has_digit(password):
        errors.append("Missing at least one digit.")
    if policy.use_symbols and not _has_symbol(password):
        errors.append("Missing at least one symbol.")

    max_run = _max_consecutive_repeats(password)
    if max_run > policy.max_consecutive_repeats:
        errors.append(f"Too many consecutive repeated characters (max run = {max_run}).")

    if _contains_common_sequence(password):
        errors.append("Contains a common keyboard/alphabet/number sequence (easy to guess).")

    if _looks_like_date(password):
        errors.append("Looks like it contains a date/year pattern (often guessable).")

    # Weak if only one character class even if policy allows it
    classes = sum([_has_lower(password), _has_upper(password), _has_digit(password), _has_symbol(password)])
    if classes <= 1:
        errors.append("Only one character type detected (too predictable).")

    return errors



def label_from_entropy(entropy_bits: float) -> str:
    # Simple labels (approximate)
    if entropy_bits < 40:
        return "Weak"
    if entropy_bits < 60:
        return "OK"
    if entropy_bits < 80:
        return "Strong"
    return "Very strong"