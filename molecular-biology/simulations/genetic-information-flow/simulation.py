"""Toy short-fragment alphabet operations; no real gene or sequence design."""
from itertools import product

MAX_BASES=60
CODONS=dict(zip(("".join(c) for c in product("UCAG",repeat=3)),
                "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))


def validate(sequence,alphabet):
    if not isinstance(sequence,str) or not 0<len(sequence)<=MAX_BASES or set(sequence)-set(alphabet):
        raise ValueError("short uppercase sequence with valid alphabet required")


def reverse_complement(dna):
    validate(dna,"ACGT")
    return dna.translate(str.maketrans("ACGT","TGCA"))[::-1]


def transcribe_coding(dna):
    validate(dna,"ACGT")
    return dna.replace("T","U")


def translate(rna):
    validate(rna,"ACGU")
    if len(rna)%3:
        raise ValueError("complete codons required")
    result=[]
    for i in range(0,len(rna),3):
        residue=CODONS[rna[i:i+3]]
        if residue=="*":
            break
        result.append(residue)
    return "".join(result)


if __name__=="__main__":
    dna="ATGGCTTAA"
    rna=transcribe_coding(dna)
    print("coding_DNA,reverse_complement,RNA,one_letter_amino_acids")
    print(dna,reverse_complement(dna),rna,translate(rna),sep=",")
