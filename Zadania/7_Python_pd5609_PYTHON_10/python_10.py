def charakterystyka_bialka(sekwencja, masa=None, pI=None):
	return f"Białko o sekwencji: {sekwencja}\nMasa: {masa} kDa  Punkt izoelektryczny: {pI}"

def sumuj_cechy_bialek(**kwargs):
	masy = [wartosc for nazwa, wartosc in kwargs.items() if nazwa.startswith("masa")]
	punkty_izoelektryczne = [wartosc for nazwa, wartosc in kwargs.items() if nazwa.startswith("pI")]

	suma_mas = sum(masy)
	sredni_pI = sum(punkty_izoelektryczne) / len(punkty_izoelektryczne) if punkty_izoelektryczne else None
	
	return suma_mas, sredni_pI


bialko1 = charakterystyka_bialka(
    sekwencja="FVNQHLCGSHLVEALYLVCGERGFFYTPKT",
    pI=6.90,
    masa=3.43,)

bialko2 = charakterystyka_bialka(
    sekwencja="LVCGERGFFYTPKT",
    pI=7.05,
    masa=2.13,)

print(f"Białko 1: {bialko1} \nBiałko 2: {bialko2}")

suma, sredni = sumuj_cechy_bialek(
	masa1=3.43, pI1=6.90,
	masa2=2.13, pI2=7.05,)

print(f"\nSuma mas białek: {suma} kDa")
print(f"Średni punkt izoelektryczny: {sredni}")
