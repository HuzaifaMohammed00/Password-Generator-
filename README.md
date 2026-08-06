# Password Generator

A simple Python command-line tool that generates random passwords using letters, digits, and symbols.

## How It Works

The script builds a pool of possible characters by combining:
- All English letters (uppercase + lowercase) — `string.ascii_letters`
- All digits — `string.digits`
- All punctuation symbols — `string.punctuation`

It then uses Python's built-in `random` module (`random.choices()`) to randomly pick characters from that pool and joins them into a password.

## Tech Used

- Python 3
- Built-in `random` module
- Built-in `string` module

## Usage

```bash
python main.py
```

This currently generates a random password made of a mix of letters, digits, and symbols.

## Example Output

```
z9tD!=Rj4T
```

## Future Improvements

- [ ] Let the user choose the password length
- [ ] Let the user choose which character types to include (letters only, digits only, etc.)
- [ ] Add password strength/entropy feedback
- [ ] Switch to the `secrets` module for cryptographically secure randomness

## Author

Built as part of learning Python and exploring the `random` module.
