def count_nucleotides(sequence):
    sequence = sequence.upper()

    counts = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

    return counts

def calculate_gc_content(sequence):
    sequence = sequence.upper()

    g_count = sequence.count("G")
    c_count = sequence.count("C")

    gc_content = ((g_count + c_count) /
                  len(sequence)) * 100

    return gc_content

def get_complement(sequence):
    sequence = sequence.upper()

    complement_map = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
    }

    complement = ""

    for base in sequence:
        complement += complement_map[base]

    return complement