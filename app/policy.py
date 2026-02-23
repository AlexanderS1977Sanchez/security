# app/policy.py
from dataclasses import dataclass

from .config import DEFAULT_COMPUTER_LENGTH, MIN_USER_LENGTH, MAX_LENGTH


@dataclass(frozen=True)
class PasswordPolicy:
    length: int
    use_lower: bool = True
    use_upper: bool = True
    use_digits: bool = True
    use_symbols: bool = True
    min_each_type: int = 1
    avoid_ambiguous: bool = True
    max_consecutive_repeats: int = 2  # e.g., "aaa" would violate


def computer_policy() -> PasswordPolicy:
    # Strong defaults chosen by the computer
    return PasswordPolicy(
        length=DEFAULT_COMPUTER_LENGTH,
        use_lower=True,
        use_upper=True,
        use_digits=True,
        use_symbols=True,
        min_each_type=1,
        avoid_ambiguous=True,
        max_consecutive_repeats=2,
    )


def user_policy(
    length: int,
    use_lower: bool,
    use_upper: bool,
    use_digits: bool,
    use_symbols: bool,
    avoid_ambiguous: bool = True,
) -> PasswordPolicy:
    if length < MIN_USER_LENGTH:
        length = MIN_USER_LENGTH
    if length > MAX_LENGTH:
        length = MAX_LENGTH

    # Must select at least one character group
    if not any([use_lower, use_upper, use_digits, use_symbols]):
        # fallback to safe defaults
        use_lower, use_upper, use_digits, use_symbols = True, True, True, True

    return PasswordPolicy(
        length=length,
        use_lower=use_lower,
        use_upper=use_upper,
        use_digits=use_digits,
        use_symbols=use_symbols,
        min_each_type=1,
        avoid_ambiguous=avoid_ambiguous,
        max_consecutive_repeats=2,
    )