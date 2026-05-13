# D la m y el v
A = [[1, 1, 1],
     [2, -1, 1],
     [1, 2, -1]]
b = [12, 7, 6]

n = len(A)

# 
for i in range(n):
    A[i].append(b[i])

print("Matriz aumentada inicial:")
for fila in A:
    print(fila)
print()

# --- El
for i in range(n):
    # Pivado
    pivot = A[i][i]
    for j in range(i, n+1):
        A[i][j] = A[i][j] / pivot
    
    # Eli abajo
    for k in range(i+1, n):
        fact = A[k][i]
        for r in range(i, n+1):
            A[k][r] = A[k][r] - fact * A[i][r]
    
    print(f"Después de la iteración {i+1}:")
    for fila in A:
        print(fila)
    print()

# --- Sustitución regresiva ---
x = [0] * n
for i in range(n-1, -1, -1):
    x[i] = A[i][n]
    for k in range(i+1, n):
        x[i] = x[i] - A[i][k] * x[k]

print("Solución del sistema:")
print(x)
