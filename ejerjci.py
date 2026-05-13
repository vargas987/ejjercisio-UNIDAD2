import numpy as np

def lu_factorization(A):
  
    # Verificación inicial: la matriz debe ser cuadrada
    n, m = A.shape
    if n != m:
        raise ValueError("La matriz debe ser cuadrada.")

    # Inicializamos las matrices L y U
    L = np.zeros((n, n))
    U = np.zeros((n, n))
    
    # Aseguramos que la diagonal de L sea 1
    for i in range(n):
        L[i, i] = 1.0

    # Paso 1: Cálculo del primer elemento de U
    if A[0, 0] == 0:
        print("SALIDA ('Factorización imposible')")
        return None, None
    U[0, 0] = A[0, 0]

    # Pasos 2 y 3: Bucle principal para i desde 0 hasta n-1
    for i in range(n):
        # Parte del Paso 5: Cálculo de la i-ésima fila de U y la i-ésima columna de L
        for j in range(i, n):
            # i-ésima fila de U (paso 5 - primera fórmula)
            sum_u = sum(L[i, k] * U[k, j] for k in range(i))
            U[i, j] = A[i, j] - sum_u

            # i-ésima columna de L (paso 5 - segunda fórmula)
            if i < n and j > i:
                 sum_l = sum(L[j, k] * U[k, i] for k in range(i))
                 if U[i, i] == 0:
                     print("SALIDA ('Factorización imposible' - u_ii es cero)")
                     return None, None
                 L[j, i] = (A[j, i] - sum_l) / U[i, i]

        # Parte del Paso 4: Verificación del elemento diagonal de U
        if U[i, i] == 0:
            print("SALIDA ('Factorización imposible' - u_ii es cero)")
            return None, None
    
    # Verificación del último elemento (Paso 6)
    # Esto ya está implícito en el bucle principal, pero es una buena práctica
    # comprobar si la matriz es singular (det(A) = 0).
    # La singularidad es detectada cuando un elemento diagonal de U es 0.

    return L, U

# --- Ejemplo de uso ---
A = np.array([[2, 1, 3],
              [4, 2, 7],
              [6, 3, 10]], dtype=float)

L, U = lu_factorization(A)

if L is not None and U is not None:
    print("Matriz A original:")
    print(A)
    print("\nMatriz L:")
    print(L)
    print("\nMatriz U:")
    print(U)
    print("\nVerificación: L @ U =")
    print(L @ U) # @ es el operador de producto matricial en Python
    
    # Otro ejemplo con una matriz que causa un error
    print("\n--- Ejemplo con matriz que causa error ---")
    B = np.array([[0, 1], [1, 2]], dtype=float)
    lu_factorization(B)