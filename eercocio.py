import numpy as np

def forward_substitution(L, B):
    """
    Resuelve un sistema de ecuaciones lineales L*Y = B usando sustitución hacia adelante.

    :param L: La matriz triangular inferior.
    :param B: El vector de constantes.
    :return: El vector de solución Y.
    """
    n = L.shape[0]
    Y = np.zeros(n)
    
    for i in range(n):
        sum_terms = np.dot(L[i, :i], Y[:i])
        Y[i] = (B[i] - sum_terms) / L[i, i]
        
    return Y

def back_substitution(U, Y):
    """
    Resuelve un sistema de ecuaciones lineales U*X = Y usando sustitución hacia atrás.

    :param U: La matriz triangular superior.
    :param Y: El vector de constantes (solución de la primera parte).
    :return: El vector de solución X.
    """
    n = U.shape[0]
    X = np.zeros(n)
    
    for i in range(n - 1, -1, -1):
        sum_terms = np.dot(U[i, i+1:], X[i+1:])
        X[i] = (Y[i] - sum_terms) / U[i, i]
        
    return X

# --- Definición de las matrices y vectores del problema ---
# Matriz L (triangular inferior)
L = np.array([[1, 0, 0, 0],
              [2, 1, 0, 0],
              [3, 4, 1, 0],
              [-1, -3, 0, 1]], dtype=float)

# Vector de constantes B
B = np.array([8, 7, 14, -7], dtype=float)

# Matriz U (triangular superior)
U = np.array([[1, 0, 3, 3],
              [0, -1, -5, -2],
              [0, 0, 3, 13],
              [0, 0, 0, -13]], dtype=float)

# --- Solución ---
print("Paso 1: Resolviendo L*Y = B (Sustitución hacia adelante)")
Y_solucion = forward_substitution(L, B)
print("Vector de solución Y:")
print(np.round(Y_solucion, 2))  # Redondeamos para mayor claridad

print("\n---")

print("\nPaso 2: Resolviendo U*X = Y (Sustitución hacia atrás)")
X_solucion = back_substitution(U, Y_solucion)
print("Vector de solución X:")
print(np.round(X_solucion, 2)) # Redondeamos para mayor claridad