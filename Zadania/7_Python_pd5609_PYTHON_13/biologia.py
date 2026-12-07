from collections import Counter

def opis_komorki():
	return "Komórka to podstawowa jednostka życia"


def licz_nukleotydy(nukleotydy):
	licznik = Counter(nukleotydy.upper())
	wynik = {}
	for nukleotyd in "ATCG":
		wynik[nukleotyd] = licznik[nukleotyd]
	return wynik

