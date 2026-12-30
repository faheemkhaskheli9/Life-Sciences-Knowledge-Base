import unittest
from simulation import reverse_complement,transcribe_coding,translate,CODONS


class ModelTests(unittest.TestCase):
    def test_toy_flow_and_table(self):
        dna="ATGGCTTAA"
        self.assertEqual(reverse_complement(reverse_complement(dna)),dna)
        self.assertEqual(transcribe_coding(dna),"AUGGCUUAA")
        self.assertEqual(translate("AUGGCUUAA"),"MA")
        self.assertEqual(len(CODONS),64)
        self.assertEqual({codon for codon,aa in CODONS.items() if aa=="*"},{"UAA","UAG","UGA"})

    def test_invalid(self):
        for bad in ("AUGU","AUZ","A"*63):
            with self.assertRaises(ValueError):
                translate(bad)
