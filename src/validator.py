def validate_sequence(sequence):
    valid_bases = {"A", "T", "G", "C"}

    sequence = sequence.upper()

    for base in sequence:
        if base not in valid_bases:
            return False
    return True