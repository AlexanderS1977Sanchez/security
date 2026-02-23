# app/entropy.py
from __future__ import annotations

import math

from .policy import PasswordPolicy
from .generator import build_pool


def estimate_entropy_bits(password: str, policy: PasswordPolicy) -> float:
    """
    Approximate entropy: log2(pool_size^length) = length * log2(pool_size)
    pool_size is derived from enabled pools in the policy.
    This is an approximation, but useful for a quick strength indicator.
    """
    pools = build_pool(policy)
    pool_size = sum(len(chars) for chars in pools.values())

    if pool_size <= 1:
        return 0.0

    length = len(password)
    return float(length * math.log2(pool_size))