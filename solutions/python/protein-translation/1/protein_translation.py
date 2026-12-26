
"""Translating RNA sequence into proteins"""
def proteins(strand):
    """
    Arguments:
        strand(str): RNA sequence
    Returns:
        list: the translated protein
    """
    condons = {
        ("AUG",) : "Methionine",
        ("UUU", "UUC"): "Phenylalanine",
        ("UUA", "UUG"): "Leucine",
        ("UCU", "UCC", "UCA", "UCG"): "Serine",
        ("UAU", "UAC"): "Tyrosine",
        ("UGU", "UGC"): "Cysteine",
        ("UGG",): "Tryptophan",
        ("UAA", "UAG", "UGA"): "STOP"
    }
    result = []
    for index in range(0, len(strand), 3):
        result.append(strand[index: index+3])

    rna_result = []
    for condon in result:
        for condon_group, protein in condons.items():
            if condon in condon_group:
                if protein == "STOP":
                    return rna_result
                else:
                    rna_result.append(protein)
    
    return rna_result