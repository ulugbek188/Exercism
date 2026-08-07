def to_rna(dna_strand):
    result = ""

    for nucleotide in dna_strand:
        if nucleotide == "G":
            result += "C"
        if nucleotide == "C":
            result += "G"
        if nucleotide == "T":
            result += "A"
        if nucleotide == "A":
            result += "U"

    return result