nukleotydy = ["A","T","G","C","A","T","G","G"]

zasady = ("Adenina","Tymina","Cytozyna","Guanina")

print("Krotka \n Pierwszy:", zasady[0],"Ostatni:", zasady[-1])

print("Lista \n Pierwszy:", nukleotydy[0],"Ostatni:", nukleotydy[-1])

nukleotydy[1] = "C"

print("\nLista po zmianie nukleotydu:", nukleotydy)

nukleotydy.append("C")

print("\nLista po .append():", nukleotydy)


print("\nElementy listy:")

for n in nukleotydy:
    print(n)

print("\n\nElementy krotki:")
for z in zasady:
    print(z)


komplementarne = {"A" : "T", 'T': 'A', 'G': 'C', 'C': 'G'}

nukleotydy_komplementarne = [komplementarne[n] for n in nukleotydy]

print("\nNić wyjściowa:                             ", nukleotydy)
print("Nić komplementarna (Po list comprehension):", nukleotydy_komplementarne)

