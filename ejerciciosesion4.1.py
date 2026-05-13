import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

x_data = np.linspace(-5, 5, 20)  # Genera 20 puntos entre -5 y 5
y_data = -(x_data - 0.5)**2 + 10 + np.random.normal(0, 1, 20) 


df = pd.DataFrame({
    'x': x_data,
    'y': y_data
})


x = df['x'].values
y = df['y'].values


coeficientes = np.polyfit(x, y, 1) 
b = coeficientes[0]  
a = coeficientes[1]  

y_fit = a + b * x

plt.figure(figsize=(9, 6))


plt.scatter(x, y, color='black', s=50, label='Puntos de Datos')


plt.plot(x, y_fit, color='gray', linewidth=2, linestyle='-', label='Línea de Regresión Lineal')

plt.title('Regresión Lineal en Datos con Tendencia No Lineal', fontsize=16)
plt.xlabel('Eje X', fontsize=12)
plt.ylabel('Eje Y', fontsize=12)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.legend(fontsize=10, loc='upper right')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()