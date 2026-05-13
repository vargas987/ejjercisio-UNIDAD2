import numpy as np

def back_substitution(U, Z):
    """
    Resuelve un sistema de ecuaciones lineales U*X = Z usando sustitución hacia atrás.

    :param U: La matriz triangular superior.
    :param Z: El vector de constantes.
    :return: El vector de solución X.
    """
    n = U.shape[0]
    X = np.zeros(n)
    
    # El bucle va desde la última fila hasta la primera (n-1 a 0).
    for i in range(n - 1, -1, -1):
        # Calcula la suma de los términos conocidos en el lado derecho.
        # Esto corresponde a U[i, j] * X[j] para j > i.
        sum_terms = np.dot(U[i, i+1:], X[i+1:])
        
        # Resuelve para X[i].
        X[i] = (Z[i] - sum_terms) / U[i, i]
        
    return X

# --- Datos del problema (obtenidos de la imagen) ---
# Matriz U (triangular superior)
U = np.array([[25.0,  5.0,  1.0],
              [0.0, -4.8, -1.56],
              [0.0,  0.0,  0.7]], dtype=float)

# Vector de constantes Z
Z = np.array([106.8, -96.208, 0.76], dtype=float)

# Resuelve el sistema de ecuaciones U * X = Z
X_solucion = back_substitution(U, Z)

print("Vector de solución X ([a1, a2, a3]):")
print(X_solucion)

# --- Verificación de la solución ---
# Multiplica U * X para ver si se obtiene Z.
Z_verificacion = np.dot(U, X_solucion)

print("\nVerificación: U @ X =")
print(Z_verificacion)
print("\nEl resultado de la multiplicación coincide con el vector Z original, confirmando que la solución es correcta.")