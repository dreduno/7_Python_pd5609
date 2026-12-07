import pandas as pd
import matplotlib.pyplot as plt
import time
import numpy as np

plik = "sekwencje.txt"

class Sekwencja:
	def __init__(self, nazwa, sekwencja):
		self.nazwa = nazwa
		self.sekwencja = sekwencja.upper()
		self.dlugosc = len(self.sekwencja)
		gc = self.sekwencja.count("G") + self.sekwencja.count("C") 
		self.poprawna = self.dlugosc > 0 and set(self.sekwencja).issubset("ATCG")
		if self.dlugosc > 0:
			self.gc = round(gc / self.dlugosc * 100, 2)
		else:
			self.gc = 0

def wczytaj_plik(nazwa_pliku):
	nazwy, teksty = [], []
	with open(nazwa_pliku) as plik:
		for linia in plik:
			linia = linia.strip()
			if linia.startswith(">"):
				nazwy.append(linia[1:])
				teksty.append("")
			elif linia:
				teksty[-1] += linia
		return [Sekwencja(n, s) for n, s in zip(nazwy, teksty)]

def sekwencja_uzytkownika(nazwa_pliku, sekwencje):
	nazwa = input("\nPodaj nazwę swojej sekwencji:").strip()
	sekwencja = Sekwencja(nazwa, input("Podaj swoją sekwencję DNA:").strip())
	if not sekwencja.poprawna:
		print("Niepoprawna sekwencja!")
	if sekwencja.sekwencja in [s.sekwencja for s in sekwencje]:
		print("Taka sekwencja jest już zapisana w pliku")
		time.sleep(3)
		return None
	elif sekwencja.sekwencja == "":
		print("Nie wprowadzono sekwencji użytkownika")
		time.sleep(3)
		return None
	with open(nazwa_pliku, "a") as plik:
		plik.write(f">{sekwencja.nazwa}\n{sekwencja.sekwencja}\n")
	return sekwencja

def tworzenie_df(sekwencje):
	slownik = {s.nazwa: s.sekwencja for s in sekwencje}
	df = pd.DataFrame(list(slownik.items()), columns=["Nazwa", "Sekwencja"])
	df["Długość"] = df["Sekwencja"].str.len()
	for nukleotyd in "ATCG":
		df[nukleotyd] = df["Sekwencja"].str.count(nukleotyd)
	df["Zawartość GC [%]"] = round(df["G"] + df["C"] / df["Długość"] * 100, 2)
	df["Poprawna"] = df["Sekwencja"].apply(lambda s: s != "" and set(s).issubset("ATCG"))
	return df

def czyszczenie(df):
	df = df.drop_duplicates(subset="Sekwencja")
	df =df[df["Poprawna"]].drop(columns="Poprawna")
	return df.reset_index(drop=True)

def wizualizacja(df):
	fig, axis = plt.subplots(3, 1, figsize=(16, 14), sharex=True)

	axis[0].bar(df["Nazwa"], df["Długość"], color="steelblue")
	axis[0].set_title("Długość sekwencji")
	axis[0].set_ylabel("Długość [nt]")

	axis[1].bar(df["Nazwa"], df["Zawartość GC [%]"], color="darkorange")
	axis[1].axhline(df["Zawartość GC [%]"].mean(), color="black", linestyle="--", label="średnia")
	axis[1].set_title("Zawartość GC w sekwencjach")
	axis[1].set_ylabel("Zawartość GC [%]")
	axis[1].legend()

	dol = 0
	for nukleotyd, kolor in zip(["A", "T", "G", "C"], ["green", "red", "gold", "blue"]):
		axis[2].bar(df["Nazwa"], df[nukleotyd], bottom=dol, color=kolor, label=nukleotyd)
		dol = dol + df[nukleotyd]
	axis[2].set_title("Skład nukleotydów w sekwencjach")
	axis[2].set_ylabel("Liczba nukleotydów")
	axis[2].legend()

	for a in axis:
		a.tick_params(axis="x", rotation=45)

	plt.tight_layout()
	plt.savefig("wizualizacje.svg")
	plt.show()

def wykres_dlugosci(df):
	plt.figure(figsize=(6, 7))
	plt.boxplot(df["Długość"], widths=0.4, showfliers=False)
	x = np.random.uniform(0.85, 1.15, len(df))
	plt.scatter(x, df["Długość"], color="gray", alpha=0.7, zorder=3)
	plt.xticks([1],["Sekwencje"])
	plt.title("Rozkład długości sekwencji")
	plt.ylabel("Długość [nt]")
	plt.tight_layout()
	plt.savefig("rozklad_dlugosci.svg")
	plt.show() 

def main():	
	try:
		sekwencje = wczytaj_plik(plik)
	except FileNotFoundError:
		print(f"Błąd: nie znaleziono pliku {plik}.")
		return
	nowa = sekwencja_uzytkownika(plik, sekwencje)
	if nowa:

		sekwencje.append(nowa)

	print(f"\nParametry sekwencji:")
	for s in sekwencje:
		print(f"{s.nazwa} długość: {s.dlugosc} Zawartość GC: {s.gc}%")

	df = tworzenie_df(sekwencje)
	df = czyszczenie(df)
	print(f"\nPo usunięciu duplikatów i wadliwych sekwencji zostało {len(df)} z {len(sekwencje)}:")
	print(df.drop(columns="Sekwencja").to_string(index=False))
	
	wizualizacja(df)
	wykres_dlugosci(df)

main()
