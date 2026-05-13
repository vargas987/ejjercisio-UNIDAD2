import numpy as np

def lu_doolittle(A):
   
    n = A.shape[0]
    L = np.eye(n)  # Crea una matriz identidad (diagonal con 1s) para L
    U = np.zeros((n, n))
    
    # Bucle principal para calcular los elementos de L y U
    for i in range(n):
        # Calcula la i-ésima fila de U
        for j in range(i, n):
            suma_valor = sum(L[i, k] * U[k, j] for k in range(i))
            U[i, j] = A[i, j] - suma_valor
        
        # Si un elemento diagonal de U es cero, la factorización es imposible
        if U[i, i] == 0:
            print("Error: La factorización LU es imposible para esta matriz.")
            return None, None
            
        # Calcula la i-ésima columna de L
        for j in range(i + 1, n):
            suma_valor = sum(L[j, k] * U[k, i] for k in range(i))
            L[j, i] = (A[j, i] - suma_valor) / U[i, i]
            
    return L, U

# --- Definición de la matriz del problema ---
A = np.array([[25, 5, 1],
              [64, 8, 1],
              [144, 12, 1]], dtype=float)

# Realiza la descomposición LU
L, U = lu_doolittle(A)

# Muestra los resultados si la descomposición fue exitosa
if L is not None and U is not None:
    print("Matriz A original:")
    print(A)
    print("\nMatriz L (Triangular Inferior):")
    print(L)
    print("\nMatriz U (Triangular Superior):")
    print(U)

    # Verificación: Multiplica L y U para confirmar que dan la matriz original
    print("\nVerificación: L @ U =")
    print(np.dot(L, U))