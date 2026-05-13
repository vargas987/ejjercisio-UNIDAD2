import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# ====================================================================
# 1. Definición de Datos
# ====================================================================

# Convertimos los datos a arrays de NumPy, tal como se recomienda en la imagen
x = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y = np.array([1.1, 2.0, 2.9, 4.2, 5.0])

# Opcional: Crear un DataFrame de Pandas para mejor visualización de los datos
df = pd.DataFrame({'x': x, 'y': y})
print("--- Datos de entrada ---")
print(df)
print("-" * 30)

# ====================================================================
# 2. Desarrollo del Método (Regresión Lineal con numpy.polyfit)
# ====================================================================

# np.polyfit(x, y, 1) realiza la regresión lineal (polinomio de grado 1)
# Devuelve los coeficientes [b, a] para la ecuación de la recta: y = b*x + a
coeficientes = np.polyfit(x, y, 1) 
b = coeficientes[0] # Pendiente (slope)
a = coeficientes[1] # Intercepto (y-intercept)


y_fit = a + b * x


residuals = y - y_fit

ss_residual = np.sum(residuals**2)  

ss_total = np.sum((y - np.mean(y))**2) 

r2 = 1 - (ss_residual / ss_total)



print("\n--- Resultados del Análisis ---")
print("Ecuación de Regresión (y = a + b*x):")
print(f"Intercepto (a): {a:.5f}")
print(f"Pendiente (b):  {b:.5f}")
print(f"Coeficiente de Determinación (R²): {r2:.5f}")
print("-" * 30)


print(f"Ecuación de Ajuste: y = {a:.4f} + {b:.4f}x")



plt.figure(figsize=(8, 6))


plt.scatter(x, y, label='Datos Originales', color='blue', s=70)

plt.plot(x, y_fit, color='red', linewidth=2, linestyle='-',
         label=f'Ajuste: $y = {a:.2f} + {b:.2f}x$ \n$R^2$ = {r2:.3f}')

plt.title('Regresión Lineal Simple de los Datos Proporcionados', fontsize=14)
plt.xlabel('Eje X', fontsize=12)
plt.ylabel('Eje Y', fontsize=12)


plt.legend(fontsize=10, loc='upper left')
plt.grid(True)

plt.show()