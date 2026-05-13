import numpy as np

def solve_lu(L, U, C):
    """
    Resuelve un sistema de ecuaciones lineales A*X = C usando las matrices
    L y U de la factorización LU de A.

    :param L: La matriz triangular inferior.
    :param U: La matriz triangular superior.
    :param C: El vector de constantes.
    :return: El vector de solución X.
    """
    n = L.shape[0]

    # Paso 1: Resolver L * Z = C usando sustitución hacia adelante
    # El vector Z se inicializa con ceros
    Z = np.zeros(n)
    for i in range(n):
        sum_lz = np.dot(L[i, :i], Z[:i])
        Z[i] = (C[i] - sum_lz) / L[i, i]

    # Paso 2: Resolver U * X = Z usando sustitución hacia atrás
    # El vector X (la solución final) se inicializa con ceros
    X = np.zeros(n)
    for i in range(n - 1, -1, -1):
        sum_ux = np.dot(U[i, i+1:], X[i+1:])
        X[i] = (Z[i] - sum_ux) / U[i, i]
    
    return X

# --- Datos del problema ---
# Matriz L de la imagen
L = np.array([[1.0,  0.0, 0.0],
              [2.56, 1.0, 0.0],
              [5.76, 3.5, 1.0]], dtype=float)

# Matriz U de la imagen
U = np.array([[25.0,  5.0,  1.0],
              [0.0, -4.8, -1.56],
              [0.0,  0.0,  0.7]], dtype=float)

# Vector de constantes C (se asume un vector de ejemplo para la demostración)
# Si no se proporciona un vector C, se puede crear uno arbitrario.
# Para este ejemplo, crearemos un C tal que A * [1, 1, 1] = C
A = np.dot(L, U)
C = np.dot(A, np.array([1, 1, 1])) 

print("Matriz A:")
print(A)
print("\nVector de constantes C:")
print(C)

# Resolver el sistema
X_solucion = solve_lu(L, U, C)

print("\nVector de solución X:")
print(X_solucion)

# Verificación del resultado
print("\nVerificación: A @ X = C")
print(np.dot(A, X_solucion))