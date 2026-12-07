dna1 = "AGATA"
dna2 = "TCTAT"
dna3 = "AGTCGCGCCCGGGTGGAATCGATCG"

sekwencje = [dna1, dna2, dna3]

print(f"Ostatnie cztery nukleotydy sekwencji {dna3} to:", dna3[-4:])

dna_1_3 = dna1 + dna3

print(f"Sekwencja {dna1} plus {dna3} równa się: \n{dna_1_3}")

opis = "Sekwencja {} jest komplementarna wobec sekwencji {}".format(dna2, dna1)

for i in sekwencje:
	gc_count = i.count("G") + i.count("C")
	print(f"Zawartość GC sekwencji {i} wynosi: {gc_count}")
exit()
