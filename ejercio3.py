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
    
    # Bucle inverso para la sustitución hacia atrás
    # Va desde el último elemento (n-1) hasta el primero (0)
    for i in range(n - 1, -1, -1):
        # Suma de los términos conocidos (U[i, j] * X[j] para j > i)
        sum_terms = np.dot(U[i, i+1:], X[i+1:])
        
        # Calcular el valor de X[i]
        X[i] = (Z[i] - sum_terms) / U[i, i]
        
    return X

# --- Ejemplo de uso con datos de la factorización LU ---

# Vector Z proporcionado en la imagen
Z = np.array([106.8, -96.208, 0.76], dtype=float)

# Matriz U (se asume que es la misma del ejercicio anterior)
U = np.array([[25.0,  5.0,  1.0],
              [0.0, -4.8, -1.56],
              [0.0,  0.0,  0.7]], dtype=float)

print("Matriz U:")
print(U)
print("\nVector Z:")
print(Z)

# Resolver el sistema U * X = Z
X_solucion = back_substitution(U, Z)

print("\nVector de solución X:")
print(X_solucion)

# Verificación
print("\nVerificación: U @ X = Z")
print(np.dot(U, X_solucion))