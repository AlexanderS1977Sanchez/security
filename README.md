# Secure Password Generator (Computer vs User Mode)

A small Python CLI project that generates secure passwords using cryptographically
strong randomness (`secrets`), validates common weakness patterns, and estimates
password entropy.

## Features
- **Computer mode:** strong defaults (recommended).
- **User mode:** choose rules (length, character groups, avoid ambiguous chars).
- Validation checks:
  - length, required character groups
  - common sequences (e.g., 1234, abcd, qwer)
  - too many consecutive repeated characters
  - date/year patterns
- Entropy estimate + strength label (Weak / OK / Strong / Very strong)

## Requirements
- Python 3.11+ recommended
- No external packages needed

## Run
From the project root:

```bash
python main.py