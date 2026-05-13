import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
y = np.array([1, 1.5, 2, 3, 4, 5, 8, 10, 13])
n = len(x) 


sum_x = np.sum(x)
sum_y = np.sum(y)
sum_x_sq = np.sum(x**2)
sum_xy = np.sum(x * y)

m = (n * sum_xy - sum_x * sum_y) / (n * sum_x_sq - sum_x**2)
b = (sum_y - m * sum_x) / n
y_est = m * x + b
r = np.corrcoef(x, y)[0, 1]
r_sq = r**2
sum_sq_error = np.sum((y - y_est)**2)
S_y_x = np.sqrt(sum_sq_error / (n - 2))

print("--- Resultados de la Regresión Lineal ---")
print(f"Pendiente (m): {m:.4f}")
print(f"Intersección (b): {b:.4f}")
print(f"Ecuación de la Línea Recta: y = {m:.4f}x + {b:.4f}")
print("-" * 35)
print(f"Coeficiente de Correlación (r): {r:.4f}")
print(f"Coeficiente de Determinación (r^2): {r_sq:.4f}")
print(f"Error Estándar de la Estimación (S_y/x): {S_y_x:.4f}")
print("-" * 35)

if r_sq >= 0.8:
    evaluacion = "El ajuste es MUY BUENO. La línea de regresión explica la mayor parte de la variación en 'y'."
elif r_sq >= 0.5:
    evaluacion = "El ajuste es MODERADO. Existe una relación lineal notable, pero hay dispersión."
else:
    evaluacion = "El ajuste es DÉBIL. La línea de regresión lineal no representa bien los datos."

print(f"EVALUACIÓN DEL AJUSTE: {evaluacion}")


plt.figure(figsize=(10, 6))

plt.scatter(x, y, color='rojo', label='Datos Originales (x, y)')


plt.plot(x, y_est, color='azul', label=f'Línea de Regresión: y = {m:.2f}x + {b:.2f}')

plt.title('Regresión Lineal por Mínimos Cuadrados')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.legend()
plt.grid(True)
plt.show()