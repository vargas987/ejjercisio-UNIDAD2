import numpy as np

def interpolacion_lagrange(puntos, valor_x_interpolar):
    """
    Calcula el valor aproximado de f(x) usando el Polinomio de Interpolación de Lagrange.

    Entrada:
    - puntos: Una lista de tuplas (xi, yi).
    - valor_x_interpolar: El valor de x donde queremos interpolar (f(x)).

    Salida:
    - El valor aproximado de f(x).
    """

    # 1. Empezar con P = 0 (P es el polinomio final)
    P = 0.0
    
    # Extraer las coordenadas x e y
    X = np.array([p[0] for p in puntos])
    Y = np.array([p[1] for p in puntos])
    
    n = len(X)
    
    # 2. Para cada punto i:
    for i in range(n):
        xi = X[i]
        yi = Y[i]
        
        # 2b) Construir un factor Li = 1 (Li es el polinomio base de Lagrange)
        Li = 1.0
        
        # 2c) Para cada punto j (j ≠ i):
        for j in range(n):
            if i != j:
                xj = X[j]
                
                # Li = Li * ((x - xj) / (xi - xj))
                numerador = (valor_x_interpolar - xj)
                denominador = (xi - xj)
                
                if denominador == 0:
                    raise ValueError(f"División por cero. Los puntos x deben ser distintos. Error en xi={xi} y xj={xj}")
                    
                Li *= (numerador / denominador)
        
        # 2d) Sumar al polinomio: P = P + yi * Li
        P += yi * Li
        
    # 3. Retornar P como valor aproximado
    return P
# Definición de puntos conocidos (xi, yi)
# Ejemplo: f(x) = x^2
# Puntos: (1, 1), (2, 4), (3, 9)
puntos_ejemplo = [(1, 1), (2, 4), (3, 9)]

# Valor de x a interpolar
x_interpolar = 1.5

# Llamada a la función
valor_aproximado = interpolacion_lagrange(puntos_ejemplo, x_interpolar)

# Imprimir el resultado
print(f"Puntos dados: {puntos_ejemplo}")
print(f"Valor de x a interpolar: {x_interpolar}")
print(f"Valor aproximado P(x) = {valor_aproximado}")

# Para la función f(x) = x^2, el valor exacto es 1.5^2 = 2.25.
# La interpolación de Lagrange con una función cuadrática dará el valor exacto.
# Rango de x para la gráfica
x_min = min([p[0] for p in puntos_ejemplo])
x_max = max([p[0] for p in puntos_ejemplo])
x_rango = np.linspace(x_min - 0.5, x_max + 0.5, 100) # 100 puntos en el rango extendido

# Calcular los valores del polinomio P(x) para todo el rango
y_polinomio = []
for x in x_rango:
    # Reutilizamos la función de interpolación para cada punto del rango
    y_polinomio.append(interpolacion_lagrange(puntos_ejemplo, x))
    import matplotlib.pyplot as plt

# Configuración de la gráfica
plt.figure(figsize=(10, 6))

# Graficar los puntos originales
X_ejemplo = [p[0] for p in puntos_ejemplo]
Y_ejemplo = [p[1] for p in puntos_ejemplo]
plt.plot(X_ejemplo, Y_ejemplo, 'o', label='Puntos originales (xi, yi)', color='red', markersize=8)

# Graficar la curva del polinomio P(x)
plt.plot(x_rango, y_polinomio, '-', label='Polinomio de Lagrange P(x)', color='blue')

# Graficar el punto interpolado
plt.plot(x_interpolar, valor_aproximado, 'x', label=f'Punto interpolado P({x_interpolar})={valor_aproximado:.4f}', color='green', markersize=10, markeredgewidth=2)

# Etiquetas y leyenda
plt.title('Interpolación de Lagrange')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.axvline(x_interpolar, color='gray', linestyle='--', linewidth=0.5)
plt.axhline(valor_aproximado, color='gray', linestyle='--', linewidth=0.5)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# --- FUNCION DE INTERPOLACION DE LAGRANGE ---
def interpolacion_lagrange(puntos, valor_x_interpolar):
    P = 0.0
    X = np.array([p[0] for p in puntos])
    Y = np.array([p[1] for p in puntos])
    n = len(X)
    
    for i in range(n):
        xi = X[i]
        yi = Y[i]
        Li = 1.0
        
        for j in range(n):
            if i != j:
                xj = X[j]
                numerador = (valor_x_interpolar - xj)
                denominador = (xi - xj)
                
                if denominador == 0:
                    raise ValueError(f"División por cero. Los puntos x deben ser distintos. Error en xi={xi} y xj={xj}")
                    
                Li *= (numerador / denominador)
        
        P += yi * Li
        
    return P

# --- EJECUCION Y VISUALIZACION ---
puntos_ejemplo = [(1, 1), (2, 4), (3, 9)] # Puntos base
x_interpolar = 1.5                        # Valor a interpolar

# 1. Calcular el valor en el punto
valor_aproximado = interpolacion_lagrange(puntos_ejemplo, x_interpolar)

print(f"Puntos dados: {puntos_ejemplo}")
print(f"Valor de x a interpolar: {x_interpolar}")
print(f"Valor aproximado P(x) = {valor_aproximado:.4f}\n")


# 2. Generar datos para la curva del polinomio
X_ejemplo = [p[0] for p in puntos_ejemplo]
Y_ejemplo = [p[1] for p in puntos_ejemplo]

x_min = min(X_ejemplo)
x_max = max(X_ejemplo)
x_rango = np.linspace(x_min - 0.5, x_max + 0.5, 100)

y_polinomio = [interpolacion_lagrange(puntos_ejemplo, x) for x in x_rango]


# 3. Graficar
plt.figure(figsize=(10, 6))
plt.plot(X_ejemplo, Y_ejemplo, 'o', label='Puntos de entrada', color='red', markersize=8)
plt.plot(x_rango, y_polinomio, '-', label='Polinomio de Lagrange P(x)', color='blue')
plt.plot(x_interpolar, valor_aproximado, 'x', label=f'Punto interpolado P({x_interpolar})={valor_aproximado:.4f}', color='green', markersize=10, markeredgewidth=2)

plt.title('Interpolación de Lagrange')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.show()
