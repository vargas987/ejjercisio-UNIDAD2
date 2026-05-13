import numpy as np

def lu_factorization(A):
    """
    Realiza la factorización LU de una matriz A usando el método de Doolittle.
    
    :param A: Una matriz cuadrada de NumPy.
    :return: Un par de matrices (L, U) si la factorización es exitosa.
    """
    n = A.shape[0]
    L = np.zeros((n, n))
    U = np.zeros((n, n))
    np.fill_diagonal(L, 1)

    for i in range(n):
        # Calcula la fila i de U
        for j in range(i, n):
            U[i, j] = A[i, j] - np.dot(L[i, :i], U[:i, j])

        # Si un elemento diagonal de U es cero, la matriz es singular
        if U[i, i] == 0:
            raise ValueError("La matriz es singular, no se puede factorizar LU.")

        # Calcula la columna i de L
        for j in range(i + 1, n):
            L[j, i] = (A[j, i] - np.dot(L[j, :i], U[:i, i])) / U[i, i]

    return L, U

# Matriz A del problema
A = np.array([[1, 1, 0, 3],
              [2, 1, -1, 1],
              [3, -1, -1, 2],
              [-1, 2, 3, -1]], dtype=float)

L, U = lu_factorization(A)

print("Matriz A:")
print(A)
print("\nMatriz L (Factorización LU):")
print(L.astype(int))
print("\nMatriz U (Factorización LU):")
print(U.astype(int))