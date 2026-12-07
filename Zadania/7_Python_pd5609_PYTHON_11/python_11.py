class Organizm: 
	def __init__(self, nazwa, rodzaj):
		self.nazwa = nazwa
		self.rodzaj = rodzaj

	def opisz(self):
		return f"Organizm: {self.nazwa}, rodzaj: {self.rodzaj}"

	@staticmethod
	def transkrybuj(sekwencja):
		return sekwencja.upper().replace("T", "U")

class Bakteria(Organizm):
	def __init__(self, nazwa, rodzaj, ksztalt):
		super().__init__(nazwa, rodzaj)
		self.ksztalt = ksztalt

	def opisz(self):
		return f"{super().opisz()}, kształt {self.ksztalt}"

bakterie = [Bakteria("Proteus mirabilis", "Proteus", "pałeczka"),
    Bakteria("Staphylococcus aureus", "Staphylococcus", "ziarniak"),
    Bakteria("Vibrio cholerae", "Vibrio", "przecinkowiec"),]

for i in bakterie:
	print(i.opisz())

sekwencja = "AGATAAGATA"

print(f"\nDNA: {sekwencja}")

print(f"RNA: {Organizm.transkrybuj(sekwencja)}")


