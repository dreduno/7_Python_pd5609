sekwencje ={"1": "AGCGTGTTGACAGCTACGATAGCAGCATCGGATCGATCGACT", "2": "AGCAGCCGUUCGAUCGCGAUUUACGAGCAUG"}


for type,seq in sekwencje.items():
	czy_sekwencja_aktywna = True
	czy_sekwencja_dluga = len(seq)>20
	czy_RNA = "U" in seq and "T" not in seq
	print("Sekwencja aktywna:",type, czy_sekwencja_aktywna)
	print("Sekwencja długa:",type, czy_sekwencja_dluga)
	print("Sekwencja RNA:", type, czy_RNA)

pusta_sekwencja = ""
lista_genow = ["nag", "aga"]
pusta_lista = []
liczba_odczytow = 0
print("\nbool(sekwencja DNA):", bool(sekwencje))
print("bool(pusta_sekwencja):", bool(pusta_sekwencja))
print("bool(lista_genow):", bool(lista_genow))
print("bool(pusta_lista):", bool(pusta_lista))
print("bool(liczba_odczytow):", bool(liczba_odczytow))
print("bool(3.5):", bool(3.5))


dlugosc = len(sekwencje["1"])
print("\nDługość:", dlugosc)
print("dlugosc + 4 =", dlugosc + 4)
print("dlugosc - 6 =", dlugosc - 6)
print("dlugosc * 2 =", dlugosc * 2)
print("dlugosc / 3 =", dlugosc / 3)
print("dlugosc // 3 =", dlugosc // 3, "(liczba pełnych kodonów)")
print("dlugosc % 3 =", dlugosc % 3, "(nukleotydy poza kodonami)")

odczyty = 100
print("\nOdczyty na start:", odczyty)
odczyty += 50
print("po += 50:", odczyty)
odczyty -= 30
print("po -= 30:", odczyty)
odczyty *= 2
print("po *= 2:", odczyty)
odczyty //= 7
print("po //= 7:", odczyty)
odczyty %= 10
print("po %= 10:", odczyty)

DNA = len(sekwencje["1"])

RNA = len(sekwencje["2"])

print("\nDNA == RNA:", DNA == RNA)
print("DNA != RNA:", DNA != RNA)
print("DNA >= RNA:", DNA >= RNA)
print("DNA <= RNA:", DNA <= RNA)

exit()

