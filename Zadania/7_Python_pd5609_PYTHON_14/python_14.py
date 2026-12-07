import numpy as np

geny = ["ureC", "mrpA", "flhD", "zapA"]
proby = ["1", "2", "3"]

ekspresja = np.array([
    [2.5, 3.1, 2.8],
    [1.2, 1.5, 1.1],
    [4.0, 3.6, 4.3],
    [0.8, 1.0, 0.9],])

print(f"Macierz ekspresji czterech genów po trzy próby: {ekspresja}")

ekspresja_05 = ekspresja * 1.05

print(f"\nEkspresja genów zwiększona o 5%: {ekspresja_05}")

srednie_genow = ekspresja.mean(axis=1)
for gen, srednia in zip(geny, srednie_genow):
	print(f"Gen {gen}: {srednia}")

sumy =  ekspresja.sum(axis=0)
for proba, suma in zip(proby, sumy):
	print(f"Próba {proba}: {suma}")



ekspresja_nan = np.array([[2.5, np.nan, 2.8], [1.2, 1.5, 1.1], [4.0,  3.6, np.nan], [np.nan, 1.0,  0.9]])

print(f"\nMacierz z barakującymi wartościami (Not a Number): {ekspresja_nan}")

print("\nZwykła średnia (mean):", ekspresja_nan.mean(axis=1))

srednie_bez_nan = np.nanmean(ekspresja_nan, axis=1)
print("Średnia z pominięciem NaN (nanmean):")

for gen, srednia in zip(geny, srednie_bez_nan):
    print(f"Gen {gen}:{srednie_bez_nan}")
