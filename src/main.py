# Main program file

from validator import validate_sequence
from analyzer import count_nucleotides

sequence = input("Enter a DNA sequence: ")

if validate_sequence(sequence):
    counts = count_nucleotides(sequence)

    print("Valid DNA sequence")
    print(f"A: {counts['A']}")
    print(f"T: {counts['T']}")
    print(f"G: {counts['G']}")
    print(f"C: {counts['C']}")
    
else:
    print("Invalid DNA sequence")