import numpy as np
import pandas as pd


dane = {
    'Gen': ['GenA', 'GenB', 'GenC', 'GenD'],
    'Proba1': [5.1, 2.3, np.nan, 4.4],
    'Proba2': [3.2, 4.5, 3.9, np.nan],
    'Proba3': [6.3, 5.6, np.nan, 6.6]}

df = pd.DataFrame(dane)
print(f"DataFrame z danymi ekspresji:\n{df}")

print(f"\nBrakujące dane (NaN):\n{df.isna()}")

df_bez_nan = df.dropna()

print(f"\nDataFrame po usunięciu NaN:\n{df_bez_nan}")

kolumny = ['Proba1', 'Proba2', 'Proba3']

df_uzupelniony = df[kolumny].fillna(df[kolumny].mean())

print(f"\nDataFrame po uzupełnieniu NaN średnimi z kolumn;\n{df_uzupelniony}")

print(f"\nDane Genu A:\n{df[df['Gen'] == 'GenA']}")

print(f"\nŚrednia ekspresja genów w próbkach:\n{df[kolumny].mean()}")

print(f"\nGeny z ekspresją >4:\n{df[df['Proba1'] > 4]}")

df_uzupelniony.to_csv("wynik.csv", index=False)

print("\nWynik uzupełnionego DataFrame zapisano do wynik.csv")
