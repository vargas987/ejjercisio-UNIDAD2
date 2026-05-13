import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


fig, axes = plt.subplots(2, 4, figsize=(15, 7))
plt.suptitle('La Figura muestra la correlación por medio de diagramas de dispersión para diferentes conjuntos de datos', fontsize=14, y=1.02)


axes = axes.flatten()


ax = axes[0]
x = np.linspace(1, 10, 10)
y = -x + 11  
ax.scatter(x, y, color='black')
ax.plot(x, y, color='gray')
ax.set_title('a) cr Perfecta')


ax = axes[1]
x = np.linspace(1, 10, 10)
y = 0.8 * x + 2 + np.random.normal(0, 0.5, 10)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('b) cr Fuerte')


ax = axes[2]
x = np.linspace(1, 10, 15)
y = 0.7 * x + 1.5 + np.random.normal(0, 1.2, 15)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('c) cr Significativa')


ax = axes[3]
x = np.linspace(1, 10, 15)
y = -0.8 * x + 12 + np.random.normal(0, 1.5, 15)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('d) cr Moderada')


ax = axes[4]
x = np.linspace(1, 10, 15)
y = 0.3 * x + 4 + np.random.normal(0, 1.5, 15)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('e) cr Débil')


ax = axes[5]
x = np.linspace(1, 10, 15)
y = -0.1 * x + 7 + np.random.normal(0, 2, 15)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('f) cr Muy Débil')


ax = axes[6]
x = np.linspace(1, 10, 15)
y = 5 + np.random.normal(0, 2, 15)
coef = np.polyfit(x, y, 1)
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('g) cr Nula')


ax = axes[7]
x = np.linspace(1, 10, 15)
y = -0.5 * (x - 5.5)**2 + 8 + np.random.normal(0, 0.5, 15)
coef = np.polyfit(x, y, 1) 
ax.scatter(x, y, color='black')
ax.plot(x, coef[0] * x + coef[1], color='gray')
ax.set_title('h) cr Nula')


plt.tight_layout(rect=[0, 0, 1, 0.96]) 
plt.show()