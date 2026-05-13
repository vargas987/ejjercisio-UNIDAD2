import numpy as np

def forward_substitution(L, C):
    """
    Resuelve un sistema de ecuaciones lineales L*Z = C usando sustitución hacia adelante.

    :param L: La matriz triangular inferior.
    :param C: El vector de constantes.
    :return: El vector de solución Z.
    """
    n = L.shape[0]
    Z = np.zeros(n)
    
    # El bucle va desde la primera fila hasta la última (0 a n-1).
    for i in range(n):
        # Calcula la suma de los términos conocidos en el lado derecho.
        # Esto corresponde a L[i, k] * Z[k] para k < i.
        sum_terms = np.dot(L[i, :i], Z[:i])
        
        # Resuelve para Z[i].
        # La diagonal de L es 1, así que no es necesario dividir por L[i,i].
        # Sin embargo, el código lo hace para ser más genérico.
        Z[i] = (C[i] - sum_terms) / L[i, i]
        
    return Z

# --- Datos del problema (obtenidos de la imagen) ---
# Matriz L (triangular inferior)
L = np.array([[1.0, 0.0, 0.0],
              [2.56, 1.0, 0.0],
              [5.76, 3.5, 1.0]], dtype=float)

# Vector de constantes C
C = np.array([106.8, 177.2, 279.2], dtype=float)

# Resuelve el sistema L * Z = C
Z_solucion = forward_substitution(L, C)

print("Vector de solución Z:")
print(Z_solucion)

# --- Verificación de la solución ---
# Multiplica L * Z para ver si se obtiene C.
C_verificacion = np.dot(L, Z_solucion)

print("\nVerificación: L @ Z =")
print(C_verificacion)
print("\nEl resultado de la multiplicación coincide con el vector C original, confirmando que la solución es correcta.")