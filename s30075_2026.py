# Album: 30075
# Date: 2026-09-05
# Description: DNA sequence generator in FASTA format with additional features

import random


def generate_sequence(length: int) -> str:
    """Returns a random DNA sequence of the specified length."""
    return ''.join(random.choice(['A', 'C', 'G', 'T']) for _ in range(length))


def validate_positive_int(prompt: str, min_val: int = 1, max_val: int = 100000) -> int:
    """Gets an integer from the user in a range."""
    while True:
        value = input(prompt)
        try:
            value = int(value)
            if min_val <= value <= max_val:
                return value
            else:
                print("Error! Value must be in range [1,100000].")
        except:
            print("Error! Value must be integer.")


def validate_id():
    """Validates sequence ID (no whitespace)."""
    while True:
        seq_id = input("Enter sequence ID: ")
        if " " not in seq_id and seq_id != "":
            return seq_id
        else:
            print("Error: ID cannot contain whitespace.")


def main():
    """Main program function."""


if __name__ == "__main__":
    main()