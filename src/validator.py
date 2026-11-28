# can my program accept a DNA sequence and tell me if it's valid?
def validate_sequence(sequence):
    # creates a collection of allowed DNA bases
    valid_bases = {"A", "T", "G", "C"}

    # converts 'atgc' to 'ATGC'; user can type either lower or upper case.
    sequence = sequence.upper()

    # reads one character at a time
    for base in sequence:
        if base not in valid_bases:
            return False
    return True