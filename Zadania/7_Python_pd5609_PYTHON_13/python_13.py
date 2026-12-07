import os
from datetime import datetime
import biologia

print(biologia.opis_komorki())

katalog = os.path.expanduser("~/4_Python/dane_bio")

if not os.path.exists(katalog):
	os.makedirs(katalog)
	
sekwencja = "AGATAAGATA"

wynik_liczenia = biologia.licz_nukleotydy(sekwencja)

lokalizacja = os.path.join(katalog, "nukleotydy.txt")

czas = datetime.now()

with open(lokalizacja, "w") as plik:
	plik.write(f"Data utworzenia pliku: {czas}")
	plik.write(f"\nSekwencja: {sekwencja}")
	for nukleotyd, liczba in wynik_liczenia.items():
		plik.write(f"\n{nukleotyd}: {liczba}")


print(f"\nZapisano wyniki do pliku {lokalizacja}")
