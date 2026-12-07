geny_szczep_1 = {"ureC", "mrpA", "flhD", "ureC"}

funkcje_genow = {
    "ureC": "podjednostka ureazy",
    "mrpA": "główna podjednostka fimbrii MR/P",
    "flhD": "regulator syntezy wici",
}

print("Zbiór genów szczepu 1:", geny_szczep_1)

geny_szczep_1.add("zapA")

funkcje_genow["zapA"] = "metaloproteaza"

print("Po dodaniu kolejnego genu:", geny_szczep_1)

print("\nureC w zbiorze", "ureC" in geny_szczep_1)

print("ureC jest kluczem", "ureC" in funkcje_genow)

geny_szczep_1.remove("flhD")
print("\nPo usunięciu flhD:", geny_szczep_1)

print("\nGeny i funkcje:")
for gen, funkcja in funkcje_genow.items():
    print(f"{gen}:   {funkcja}")

if len(geny_szczep_1) > 3:
	print(f"\nLiczba genów jest większa niż trzy ({len(geny_szczep_1)})")
else:
	print(f"\nLiczba genów jest mniejsza niż trzy ({len(geny_szczep_1)})")

query = "ureC"

if query in funkcje_genow:
	print(f"\nFunkcja genu {query}: {funkcje_genow[query]}")
else:
	print(f"\nBrak genu {query}")

geny_szczep_2 = {"ureC", "hpmA", "mrpA", "pta"}

polaczony = geny_szczep_1.union(geny_szczep_2)

print("\nGeny szczepu 1:", geny_szczep_1)
print("\nGeny szczepu 2:", geny_szczep_2)
print("\nPołączone zbiory:", polaczony)
