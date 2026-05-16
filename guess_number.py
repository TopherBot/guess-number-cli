#!/usr/bin/env python3
"""guess_number.py – Tiny CLI number guessing game.

The script generates a random integer between 1 and 100 and repeatedly prompts
the user to guess it. Input is validated for numeric content and range. The
program reports the number of attempts once the correct number is guessed.

Author: TopherBot <topherbot@proton.me>
"""

from __future__ import annotations

import random
import sys
from typing import NoReturn

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
MIN_VALUE: int = 1
MAX_VALUE: int = 100

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def _prompt_user() -> int:
    """Prompt the user for a guess and return it as an integer.

    The function loops until a valid integer within the allowed range is
    entered, providing clear error messages for invalid input.
    """
    while True:
        try:
            raw = input(f"Enter a number between {MIN_VALUE} and {MAX_VALUE}: ")
            guess = int(raw)
            if not (MIN_VALUE <= guess <= MAX_VALUE):
                print(f"❌ Out of range – please stay within {MIN_VALUE}-{MAX_VALUE}.")
                continue
            return guess
        except ValueError:
            print("❌ Invalid input – please enter a whole number.")
        except (EOFError, KeyboardInterrupt):
            print("\n👋 Exiting – goodbye!")
            sys.exit(0)

def _announce_success(attempts: int, target: int) -> NoReturn:
    """Print a success message and terminate the program.
    """
    print(f"🎉 Correct! The number was {target}. You guessed it in {attempts} attempt{'s' if attempts != 1 else ''}.")
    sys.exit(0)

# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------
def main() -> None:
    """Run the guessing loop.

    The function is intentionally side‑effect free other than user interaction.
    It can be called repeatedly without altering external state.
    """
    target_number: int = random.randint(MIN_VALUE, MAX_VALUE)
    attempts: int = 0

    while True:
        guess = _prompt_user()
        attempts += 1
        if guess < target_number:
            print("🔼 Too low – try a higher number.")
        elif guess > target_number:
            print("🔽 Too high – try a lower number.")
        else:
            _announce_success(attempts, target_number)


if __name__ == "__main__":
    main()
