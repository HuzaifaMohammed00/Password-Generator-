"""
Password Generator
Author: Huzaifa Mohammed
A simple CLI tool to generate random passwords and save them to a local
SQLite database, organized by website.
"""

import secrets
import string
import sqlite3

DB_NAME = "passwords.db"


def create_table(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            website TEXT NOT NULL,
            password TEXT NOT NULL
        )
        """)


def get_length():
    while True:
        try:
            length = int(input("What is the length of your password? "))
            if length < 6:
                print("Please choose a length of at least 6 characters.")
                continue
            return length
        except ValueError:
            print("Please enter a valid number.")


def get_character_set():
    print("\nChoose the characters to include:")
    print("1) Letters only")
    print("2) Numbers only")
    print("3) Letters + Numbers")
    print("4) Letters + Numbers + Symbols (default)")
    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        return string.ascii_letters
    elif choice == "2":
        return string.digits
    elif choice == "3":
        return string.ascii_letters + string.digits
    else:
        return string.ascii_letters + string.digits + string.punctuation


def generate_password(charset, length):
    # secrets.choice is cryptographically secure, unlike random.choices
    return "".join(secrets.choice(charset) for _ in range(length))


def main():
    print("Welcome to Password Generator")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    create_table(cur)

    try:
        length = get_length()
        charset = get_character_set()
        website = input("Which website is this password for? ").strip()

        password = generate_password(charset, length)

        print(f"\nYour password is: {password}")
        print(f"Saved for: {website}")

        cur.execute(
            "INSERT INTO passwords (website, password) VALUES (?, ?)",
            (website, password),
        )
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
