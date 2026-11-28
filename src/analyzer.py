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

def get_reverse_complement(sequence):
    complement = get_complement(sequence)
    reverse_complement = complement[::-1] # is python slicing

    return reverse_complement

def transcribe_to_rna(sequence):
    sequence = sequence.upper()
    rna = sequence.replace("T", "U")

    return rna 