# counts A, T, G, C
def count_nucleotides(sequence):
    sequence = sequence.upper()

    counts = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

    return counts

# calculates GC percentage
def calculate_gc_content(sequence):
    sequence = sequence.upper()

    g_count = sequence.count("G")
    c_count = sequence.count("C")

    gc_content = ((g_count + c_count) /
                  len(sequence)) * 100

    return gc_content

# creates complementary strand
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

# creates reverse complement
def get_reverse_complement(sequence):
    complement = get_complement(sequence)
    reverse_complement = complement[::-1] # is python slicing

    return reverse_complement

# converts DNA to RNA
def transcribe_to_rna(sequence):
    sequence = sequence.upper()
    rna = sequence.replace("T", "U")

    return rna

# finds highest count nucleotide
def get_most_common_base(counts):
    return max(counts, key=counts.get)

# finds lowest count nucleotide
def get_least_common_base(counts):
    return min(counts, key=counts.get)

# finds a DNA pattern inside a sequence
def find_motif(sequence, motif):
    positions = []

    for i in range(len(sequence) - len(motif) + 1):
        if sequence[i:i + len(motif)] == motif:
            positions.append(i)
    return positions