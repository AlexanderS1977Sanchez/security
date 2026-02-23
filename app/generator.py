# app/generator.py
from __future__ import annotations

import secrets

from .config import LOWERCASE, UPPERCASE, DIGITS, SYMBOLS, AMBIGUOUS_CHARS
from .policy import PasswordPolicy


def _filtered(chars: str, avoid_ambiguous: bool) -> str:
    if not avoid_ambiguous:
        return chars
    return "".join(ch for ch in chars if ch not in AMBIGUOUS_CHARS)


def build_pool(policy: PasswordPolicy) -> dict[str, str]:
    pools: dict[str, str] = {}

    if policy.use_lower:
        pools["lower"] = _filtered(LOWERCASE, policy.avoid_ambiguous)
    if policy.use_upper:
        pools["upper"] = _filtered(UPPERCASE, policy.avoid_ambiguous)
    if policy.use_digits:
        pools["digits"] = _filtered(DIGITS, policy.avoid_ambiguous)
    if policy.use_symbols:
        pools["symbols"] = _filtered(SYMBOLS, policy.avoid_ambiguous)

    # Remove empty pools (in case filtering removes everything)
    pools = {k: v for k, v in pools.items() if v}

    return pools


def generate_password(policy: PasswordPolicy) -> str:
    pools = build_pool(policy)
    if not pools:
        raise ValueError("No character pools available. Check policy settings.")

    # Ensure minimum required characters from each selected pool
    required_chars = []
    for key, chars in pools.items():
        for _ in range(policy.min_each_type):
            required_chars.append(secrets.choice(chars))

    # Fill the rest from all pools combined
    all_chars = "".join(pools.values())
    remaining = policy.length - len(required_chars)
    if remaining < 0:
        # If policy.length is too small for min_each_type requirements, adjust logic
        remaining = 0

    password_chars = required_chars + [secrets.choice(all_chars) for _ in range(remaining)]

    # Shuffle securely
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)