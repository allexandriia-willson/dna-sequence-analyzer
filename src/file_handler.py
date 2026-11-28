def read_fasta_file(filepath):
    # opens the file for reading
    with open(filepath, "r") as file:
        lines = file.readlines()

    sequence = ""

    for line in lines:
        # skips the FASTA description line
        if line.startswith(">"):
            continue

        # collects the DNA sequence
        sequence += line.strip()
    return sequence