# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 21:14:54 2025

@author: loreb
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Carico i dati
df = pd.read_csv("data_inflation_wages.csv")

# Se Excel ha usato il punto e virgola come separatore:
# df = pd.read_csv("data_inflation_wages.csv", sep=";")

# 2. Costruisco un indice dei prezzi a partire dal tasso di inflazione
# Parto da indice 100 nel primo anno e applico l'inflazione cumulata
price_index = [100]
for i in range(1, len(df)):
    prev = price_index[-1]
    pi = prev * (1 + df.loc[i, "inflation_rate"] / 100)
    price_index.append(pi)

df["price_index"] = price_index

# 3. Calcolo il salario reale: nominale / (indice prezzi / 100)
df["real_wage"] = df["nominal_wage"] / (df["price_index"] / 100)

# 4. Faccio i grafici
plt.figure()
plt.plot(df["year"], df["nominal_wage"], label="Nominal wage")
plt.plot(df["year"], df["real_wage"], label="Real wage")
plt.xlabel("Year")
plt.ylabel("Wage")
plt.title("Nominal vs Real Wage")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(df["year"], df["inflation_rate"], marker="o")
plt.xlabel("Year")
plt.ylabel("Inflation rate (%)")
plt.title("Inflation over time")
plt.grid(True)
plt.show()
