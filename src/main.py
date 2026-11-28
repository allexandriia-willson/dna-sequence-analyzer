# Main program file

from validator import validate_sequence
from file_handler import read_fasta_file
from analyzer import (
    count_nucleotides, 
    calculate_gc_content,
    get_complement,
    get_reverse_complement,
    transcribe_to_rna,
    get_most_common_base,
    get_least_common_base,
    find_motif
)

# Read sequence from FASTA file
sequence = read_fasta_file (
    "sample_data/test_sequence.fasta"
)

# Motif to search for
motif = "CGA"

if validate_sequence(sequence):

    counts = count_nucleotides(sequence)
    gc_content = calculate_gc_content(sequence)
    complement = get_complement(sequence)
    reverse_complement = get_reverse_complement(sequence)
    rna_sequence = transcribe_to_rna(sequence)
    most_common = get_most_common_base(counts)
    least_common = get_least_common_base(counts)
    motif_positions = find_motif(sequence, motif)

    print("\n=== DNA Analysis Report ===")
    print(f"\nSequence Length: {len(sequence)}")

    print("\nNucleotide Counts")
    print(f"A: {counts['A']}")
    print(f"T: {counts['T']}")
    print(f"G: {counts['G']}")
    print(f"C: {counts['C']}")

    print(f"\nGC Content: {gc_content:.2f}%")

    print("\nSequence Statistics")
    print(f"Most Common Base: {most_common}")
    print(f"Least Common Bae: {least_common}")

    print(f"\nComplement: {complement}")
    print(f"Reverse Complement: {reverse_complement}")
    print(f"RNA Transcript: {rna_sequence}")

    print("\nMotif Search")
    print(f"Motif: {motif}")

    if motif_positions:
        print(f"Found at positions: {motif_positions}")
    else:
        print("Motif not found")

else:
    print("Invalid DNA sequence")