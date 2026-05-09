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
        except ValueError:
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
    """Returns sequence statistics."""
    
    nucleotides = [char for char in sequence if char.isupper()]
    length = len(nucleotides)
    
    if length == 0:
        return {'A': 0, 'C': 0, 'G': 0, 'T': 0, 'GC_content': 0}

    counts = {base: nucleotides.count(base) for base in 'ACGT'}
    stats = {base: round((count / length) * 100, 2) for base, count in counts.items()}
    
    gc_sum = counts['G'] + counts['C']
    stats["GC_content"] = round((gc_sum / length) * 100, 2)
    return stats


def insert_name(sequence: str, name: str) -> str:
    """Inserts a name at a random position in the sequence."""
    pos = random.randint(0, len(sequence))
    return sequence[:pos] + name.lower() + sequence[pos:]


def batch_generate():
    """Generates multiple sequences and saves to one file."""
    count = validate_positive_int("How many sequences to generate: ", 1, 100)

    all_fasta = ""

    for i in range(1, count + 1):
        seq_id = f"Seq_{i:03d}"
        sequence = generate_sequence(50)
        all_fasta += format_fasta(seq_id, "batch sequence", sequence)

    with open("batch.fasta", "w") as f:
        f.write(all_fasta)

    print("Batch file saved as batch.fasta")


def find_motif(sequence: str, motif: str) -> list:
    """Finds motif positions (1-indexed) in the uppercase sequence."""
    clean_seq = "".join([c for c in sequence if c.isupper()])
    positions = []
    for i in range(len(clean_seq) - len(motif) + 1):
        if clean_seq[i:i + len(motif)] == motif.upper():
            positions.append(i + 1)
    return positions


def complement(sequence: str) -> str:
    """Returns complementary DNA sequence."""
    comp_dict = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    return ''.join(comp_dict.get(nuc, nuc) for nuc in sequence)


def reverse_complement(sequence: str) -> str:
    """Returns reverse complementary DNA sequence."""
    return complement(sequence)[::-1]


def transcribe(sequence: str) -> str:
    """Transcribes DNA to RNA."""
    return sequence.replace('T', 'U')


def main():
    """Main program function."""

    mode = input("Choose mode (single/batch): ").lower()

    if mode == "batch":
        batch_generate()
        return

    length = validate_positive_int("Enter sequence length: ")
    seq_id = validate_id()
    description = input("Enter a description of the sequence: ")
    name = input("Enter your name: ")

    sequence = generate_sequence(length)
    stats = calculate_stats(sequence)

    sequence_with_name = insert_name(sequence, name)

    fasta = format_fasta(seq_id, description, sequence_with_name)

    comp_seq = complement(sequence)
    rev_comp_seq = reverse_complement(sequence)
    rna_seq = transcribe(sequence)

    fasta += format_fasta(seq_id + "_comp", "complementary", comp_seq)
    fasta += format_fasta(seq_id + "_revcomp", "reverse complementary", rev_comp_seq)
    fasta += format_fasta(seq_id + "_RNA", "transcribed RNA", rna_seq)

    motif = input("Enter motif to search: ").upper()
    positions = find_motif(sequence, motif)

    filename = f"{seq_id}.fasta"
    with open(filename, "w") as f:
        f.write(fasta)

    print(f"\nSequence saved to file: {filename}\n")

    print(f"Sequence statistics (n={length}):")
    for k in ['A', 'C', 'G', 'T']:
        print(f"{k}: {stats[k]:.2f}%")
    print(f"GC-content: {stats['GC_content']:.2f}%")

    print("Motif positions:", positions if positions else "Not found")


if __name__ == "__main__":
    main()