# Guess‑Number CLI

A minimal Python command‑line game that asks you to guess a random number between 1 and 100.

## Features
- Clear, type‑annotated code.
- Proactive validation of user input (non‑numeric or out‑of‑range entries are handled gracefully).
- No external dependencies – runs with the standard library.
- Idempotent: running the script multiple times does not produce side‑effects.

## Usage
```bash
python guess_number.py
```

Follow the prompts. After a correct guess, the program displays the number of attempts and exits.

## License
MIT – see the `LICENSE` file (included in the repository).
