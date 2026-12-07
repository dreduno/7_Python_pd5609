class Nieprawidlowaseq(Exception):
	pass

def sprawdz(sekwencja):
	dozwolone = set("ATCG")
	if not sekwencja:
		raise Nieprawidlowaseq("Pusta sekwencja")
	if  not set(sekwencja).issubset(dozwolone):
		raise Nieprawidlowaseq("Sekwencja zawiera niedozwolone znaki \nDozwolone znaki to: A, T, C, G")
	return sekwencja



wejscie = "sekwencje.txt"
try:
	with open(wejscie, "r+") as plik:
		zawartosc = plik.read()
	print(f"Zawartość pliku {wejscie}:")
	print(zawartosc)
except FileNotFoundError:
	print(f"Błąd: plik {wejscie} nie istnieje.")

seq = input("\nPodaj nową sekwencję DNA: ").strip().upper()

try:
	sprawdz(seq)
except Nieprawidlowaseq as blad:
	print(f"Błąd: {blad}")
else:
	with open("nowa_sekwencja.txt", "w") as plik:
		plik.write(seq + "\n")
	print("Zapisano sekwencję do pliku nowa_sekwencja.txt")
