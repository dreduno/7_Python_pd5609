from Bio import Entrez, SeqIO
from Bio.Align import PairwiseAligner

Entrez.email = "tokontojestnasmieci@gmail.com"

ID_genow = ["JX669568", "JX669571"]
plik_fasta = "sekwencje17.fasta"

with Entrez.efetch(db="nucleotide", id=",".join(ID_genow), rettype="fasta", retmode="text") as handle:
	rekordy = list(SeqIO.parse(handle, "fasta"))

print("Pobrane sekwencje genów:")
for rekord in rekordy:
	print(f"{rekord.id} : {len(rekord.seq)} \n {rekord.description}")


SeqIO.write(rekordy, plik_fasta, "fasta")
print(f"\nSekwencje zapisano do pliku {plik_fasta}")

seq1, seq2 = list(SeqIO.parse(plik_fasta, "fasta"))


aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 1
aligner_mismatch_score = -1
aligner_gap_score = -2

dopasowania = aligner.align(seq1.seq, seq2.seq)
best = dopasowania[0]

print(f"\nDopasowanie globalne {seq1.id} vs {seq2.id}")
print(best)
print(f"Punkty najlepszego dopasowania: {best.score}")

