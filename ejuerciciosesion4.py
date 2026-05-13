import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_excel("C:\\Users\\HP\\Downloads\\Datos2025D1.xlsx")

df = df.apply(pd.to_numeric, errors='coerce')

x = df['Temp Out']

comparables = [col for col in df.columns if col != 'Temp Out']

for col in comparables:
    y = df[col]

    mask = ~np.isnan(x) & ~np.isnan(y)
    x_clean = x[mask].values
    y_clean = y[mask].values

    if len(x_clean) < 2 or len(y_clean) < 2:
        print(f"No hay suficientes datos válidos para comparar 'Temp Out' con '{col}'")
        continue

    b, a = np.polyfit(x_clean, y_clean, 1)
    y_fit = a + b * x_clean

    plt.figure()
    plt.scatter(x_clean, y_clean, label='Datos')
    plt.plot(x_clean, y_fit, label=f'Ajuste: y = {a:.2f} + {b:.2f}x', color='red')
    plt.xlabel('Temp Out')
    plt.ylabel(col)
    plt.title(f'Regresión: Temp Out vs {col}')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()