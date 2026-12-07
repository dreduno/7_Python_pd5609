dna = str("AGATA")

print(dna, type(dna))

dna_list = list(dna)

print(dna_list, type(dna_list))

print("Długość sekwencji:", len(dna), "bp")

for i in range(len(dna)):
    print(i + 1, dna[i])

exit()
