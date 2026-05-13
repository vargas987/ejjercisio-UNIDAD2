def forward_substitution(L, b):
    """
    Resuelve el sistema Ly = b para y.
    """
    n = L.shape[0]
    y = np.zeros(n)
    for i in range(n):
        y[i] = (b[i] - np.dot(L[i, :i], y[:i])) / L[i, i]
    return y

def back_substitution(U, y):
    """
    Resuelve el sistema Ux = y para x.
    """
    n = U.shape[0]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - np.dot(U[i, i + 1:], x[i + 1:])) / U[i, i]
    return x

# Vector b del problema
b = np.array([8, 7, 14, -7], dtype=float)

# Primer paso: resolver Ly = b
y = forward_substitution(L, b)
print("\nVector intermedio y (solución de Ly=b):")
print(y.astype(int))

# Segundo paso: resolver Ux = y
x = back_substitution(U, y)
print("\nVector de solución x (solución de Ax=b):")
print(x.astype(int))

# Verificación de la solución
print("\nVerificación: A @ x =")
print(np.dot(A, x).astype(int))