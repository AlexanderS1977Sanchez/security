# app/cli.py
from __future__ import annotations

from .policy import computer_policy, user_policy
from .generator import generate_password
from .validator import validate, label_from_entropy
from .entropy import estimate_entropy_bits
from .utils import yes_no, safe_int
from .config import MIN_USER_LENGTH, MAX_LENGTH, DEFAULT_COMPUTER_LENGTH


def _print_header() -> None:
    print("=" * 60)
    print("Secure Password Generator (Computer vs User mode)")
    print("=" * 60)

def _print_result(pwd: str, entropy_bits: float, label: str) -> None:
    print("\nGenerated password:\n")
    print(pwd)
    print("\nDetails:")
    print(f"- Length: {len(pwd)}")
    print(f"- Estimated entropy: {entropy_bits:.1f} bits")
    print(f"- Strength label: {label}")

def _computer_mode() -> None:
    policy = computer_policy()

    # Allow user to change only the length in computer mode (optional)
    change_len = yes_no(f"Use default computer length ({DEFAULT_COMPUTER_LENGTH})?", default=True)
    if not change_len:
        length = safe_int(f"Enter length ({MIN_USER_LENGTH}..{MAX_LENGTH}): ", DEFAULT_COMPUTER_LENGTH)
        policy = policy.__class__(**{**policy.__dict__, "length": length})

    while True:
        pwd = generate_password(policy)
        errors = validate(pwd, policy)

        entropy_bits = estimate_entropy_bits(pwd, policy)
        label = label_from_entropy(entropy_bits)

        # If validation fails, regenerate automatically
        if errors:
            continue

        _print_result(pwd, entropy_bits, label)

        again = yes_no("\nGenerate another (computer mode)?", default=True)
        if not again:
            break

def _user_mode() -> None:
    length = safe_int(f"Password length (min {MIN_USER_LENGTH}, max {MAX_LENGTH}) [{MIN_USER_LENGTH}]: ", MIN_USER_LENGTH)

    use_lower = yes_no("Include lowercase letters?", default=True)
    use_upper = yes_no("Include uppercase letters?", default=True)
    use_digits = yes_no("Include digits?", default=True)
    use_symbols = yes_no("Include symbols?", default=True)
    avoid_ambiguous = yes_no("Avoid ambiguous characters (O/0, I/l/1)?", default=True)

    policy = user_policy(
        length=length,
        use_lower=use_lower,
        use_upper=use_upper,
        use_digits=use_digits,
        use_symbols=use_symbols,
        avoid_ambiguous=avoid_ambiguous,
    )

    while True:
        pwd = generate_password(policy)
        errors = validate(pwd, policy)
        entropy_bits = estimate_entropy_bits(pwd, policy)
        label = label_from_entropy(entropy_bits)

        if errors:
            # show why it failed (and regenerate if user wants)
            print("\nGenerated password did not meet the safety checks:")
            for e in errors:
                print(f"  - {e}")

            retry = yes_no("Regenerate automatically with the same rules?", default=True)
            if retry:
                continue
            else:
                break

        _print_result(pwd, entropy_bits, label)

        again = yes_no("\nGenerate another (user mode)?", default=True)
        if not again:
            break


def run() -> None:
    while True:
        _print_header()
        print("1) Computer generates a strong password (recommended)")
        print("2) User chooses rules (then generate + validate)")
        print("3) Exit")

        choice = input("\nSelect an option (1/2/3): ").strip()

        if choice == "1":
            _computer_mode()
        elif choice == "2":
            _user_mode()
        elif choice == "3":
            print("\nGoodbye!")
            return
        else:
            print("\nInvalid option. Try again.")