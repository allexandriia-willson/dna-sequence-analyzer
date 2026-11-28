# Main program file

from validator import validate_sequence

sequence = input("Enter a DNA sequence: ")

if validate_sequence(sequence):
    print("Valid DNA sequence")
else:
    print("Invalid DNA sequence")