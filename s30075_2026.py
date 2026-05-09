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


def format_fasta(seq_id: str, description: str, sequence: str, line_width: int = 80) -> str:
    """Returns a formatted FASTA record as a string."""
    header = f">{seq_id} {description}".strip()
    lines = [sequence[i:i + line_width] for i in range(0, len(sequence), line_width)]
    return header + "\n" + "\n".join(lines) + "\n"


def calculate_stats(sequence: str) -> dict:
    """Returns a dictionary of sequence statistics."""
    length = len(sequence)

    counts = {
        'A': sequence.count('A'),
        'C': sequence.count('C'),
        'G': sequence.count('G'),
        'T': sequence.count('T')
    }

    stats = {}
    for k, v in counts.items():
        stats[k] = round((v / length) * 100, 2)

    gc = counts['G'] + counts['C']
    stats["GC_content"] = round((gc / length) * 100, 2)

    return stats


def insert_name(sequence: str, name: str) -> str:
    """Inserts a name at a random position in the sequence."""
    pos = random.randint(0, len(sequence))
    return sequence[:pos] + name.lower() + sequence[pos:]


def main():
    """Main program function."""


if __name__ == "__main__":
    main()