# Password Generator

A Python command-line utility that generates a password using Python's `secrets` module, asks for a length and character set, and records the result alongside a website label in a local SQLite database.

## Requirements

- Python 3
- No third-party packages; the program uses Python's standard library

## Run

From the repository root:

```bash
python main.py
```

Choose a password length of at least six characters and select which character groups to include. The generated password is printed and saved in `passwords.db` in the current working directory.

## Security and privacy

The use of `secrets` provides cryptographically secure random choices, but passwords are stored as plaintext in the local SQLite database. This project does not encrypt the database or provide secure password-vault features. Use it only with disposable test data; do not store real account credentials. Protect or remove `passwords.db` after experimenting, and do not commit it.

## Learning goals

This project demonstrates secure random generation, command-line input, SQLite persistence, and parameterized database queries.
