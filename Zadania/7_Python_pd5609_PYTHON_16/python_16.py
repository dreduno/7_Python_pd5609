import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

geny = ['GenA', 'GenB', 'GenC']
proby = ['Proba1', 'Proba2', 'Proba3']
ekspresja = np.array([
    [5.1, 2.3, 7.8],
    [3.2, 4.5, 6.1],
    [4.8, 5.5, 3.9]])


df = pd.DataFrame(ekspresja, index=geny, columns=proby)
df = df.reset_index(names='Gen').melt(id_vars='Gen', var_name='Próbka', value_name='Ekspresja')

sns.lineplot(data=df, x='Próbka', y='Ekspresja', hue='Gen', marker='o')
plt.title("Zmiana ekspresji genów ABC w trzech próbkach")
plt.show()
plt.savefig("ekspresja_lineplot.svg", dpi=300)


sns.barplot(data=df, x='Próbka', y='Ekspresja', hue='Gen')
plt.title("Porównanie poziomu ekspresji genów ABC w trzech próbkach")
plt.show()
plt.savefig("ekspresja_barplot.svg", dpi=300)
