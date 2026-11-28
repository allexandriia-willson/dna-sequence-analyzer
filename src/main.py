# Main program file

from validator import validate_sequence
from analyzer import (
    count_nucleotides, 
    calculate_gc_content,
    get_complement,
    get_reverse_complement,
    transcribe_to_rna
)

from file_handler import read_fasta_file

# Read sequence from FASTA file
sequence = read_fasta_file (
    "sample_data/test_sequence.fasta"
)

if validate_sequence(sequence):

    counts = count_nucleotides(sequence)
    gc_content = calculate_gc_content(sequence)
    complement = get_complement(sequence)
    reverse_complement = get_reverse_complement(sequence)
    rna_sequence = transcribe_to_rna(sequence)

    print("\n=== DNA Analysis Report ===")
    print(f"\nSequence Length: {len(sequence)}")

    print("\nNucleotide Counts")
    print(f"A: {counts['A']}")
    print(f"T: {counts['T']}")
    print(f"G: {counts['G']}")
    print(f"C: {counts['C']}")

    print(f"\nGC Content: {gc_content:.2f}%")

    print(f"\nComplement: {complement}")
    print(f"Reverse Complement: {reverse_complement}")
    print(f"RNA Transcript: {rna_sequence}")

else:
    print("Invalid DNA sequence")