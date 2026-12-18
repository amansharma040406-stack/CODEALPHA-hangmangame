# CodeAlpha Python Programming — Task 1: Hangman Game

A simple text-based console Hangman game written in Python.

## Features
- Selects a random word from 5 predefined words (`python`, `coding`, `intern`, `script`, `github`).
- Allows guessing one letter at a time (case-insensitive).
- Limits incorrect guesses to 6.
- Validates input (rejects non-letters and multi-character entries) and warns on repeated guesses without deducting attempts.
- Option to play again after each round.

## How to Run
```bash
python hangman.py
```

## How to Run Tests
```bash
python -m unittest test_hangman.py -v
```
