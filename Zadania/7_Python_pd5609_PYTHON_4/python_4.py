# Określenie zmiennych
bakt = ["Escherichia coli", "Salmonella enterica", "Staphylococcus aureus"] # Nazwy gatunków
skrt = ["E. coli", "S. enterica", "S. aureus"] # Skróty nazw gatunków
lgen = [15, 11, 8] # Liczba dostępnych genomów

# Właściwy kod

print(type(bakt), type(skrt), type(lgen))

print("Dostępne gatunki:")
for nazwa, skrót in zip(bakt,skrt):
	print(nazwa, skrót)

print( "Łączna liczba dstępnych genomów:", sum(lgen))

exit()


