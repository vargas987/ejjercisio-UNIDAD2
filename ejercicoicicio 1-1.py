def diferencias_divididas(x_points, y_points):
    """
    Calcula la tabla de diferencias divididas de Newton.

    Args:
        x_points (list): Los valores de x.
        y_points (list): Los valores de f(x).

    Returns:
        list: La tabla triangular superior de diferencias divididas.
    """
    n = len(x_points)
    # Inicializa la tabla con los valores de y_points (diferencias de orden 0)
    tabla = [list(y_points)]

    # Itera para calcular las diferencias de orden 1 hasta n-1
    for j in range(1, n):
        diferencias_orden_j = []
        # El número de elementos en este orden es n - j
        for i in range(n - j):
            # Fórmula de la diferencia dividida de orden j:
            # f[x_i, ..., x_{i+j}] = (f[x_{i+1}, ..., x_{i+j}] - f[x_i, ..., x_{i+j-1}]) / (x_{i+j} - x_i)
            numerador = tabla[j-1][i+1] - tabla[j-1][i]
            denominador = x_points[i+j] - x_points[i]
            
            diferencia = numerador / denominador
            diferencias_orden_j.append(diferencia)
            
        tabla.append(diferencias_orden_j)
        
    return tabla

def polinomio_newton_eval(x_points, tabla_diffs, x_eval):
    """
    Evalúa el polinomio de interpolación de Newton en un punto x_eval.

    Args:
        x_points (list): Los valores de x.
        tabla_diffs (list): La tabla triangular de diferencias divididas (lista de listas).
        x_eval (float): El punto donde se desea evaluar el polinomio.

    Returns:
        float: El valor del polinomio de Newton en x_eval.
    """
    n = len(x_points)
    # Los coeficientes son la primera entrada de cada fila de la tabla
    coeficientes = [diffs[0] for diffs in tabla_diffs]
    
    # El polinomio se evalúa usando la forma anidada (Horner)
    # P_n(x) = c_0 + (x - x_0)(c_1 + (x - x_1)(c_2 + ... + (x - x_{n-1})c_n)...))
    
    # Inicializa el resultado con el coeficiente de mayor orden
    resultado = coeficientes[n-1] 
    
    # Itera desde el penúltimo coeficiente hasta el primero (descendente)
    for i in range(n - 2, -1, -1):
        resultado = coeficientes[i] + (x_eval - x_points[i]) * resultado
        
    return resultado

# --- DATOS DEL PROBLEMA ---
x_points = [1.0, 1.3, 1.6, 1.9, 2.2]
y_points = [0.7651977, 0.6200860, 0.4554022, 0.2818186, 0.1103623]

# 1. CÁLCULO DE LA TABLA DE DIFERENCIAS DIVIDIDAS
tabla = diferencias_divididas(x_points, y_points)

# 2. IMPRESIÓN DE LA TABLA
print("--- TABLA DE DIFERENCIAS DIVIDIDAS ---")
n = len(x_points)
headers = ["i", "xi", "f(xi)"] + [f"f[x{n-1-i}...x{n-1}]" for i in range(n-1)]
print(f"{'|':<3} {'xi':<10} {'f(xi)':<12} {'f[x_i,x_{i+1}]':<15} {'f[...,x_{i+2}]':<15} {'f[...,x_{i+3}]':<15} {'f[...,x_{i+4}]':<15}")
print("-" * 88)

# Imprime las filas de la tabla
for i in range(n):
    line = f"{i:<3}| {x_points[i]:<10.1f} {tabla[0][i]:<12.7f} "
    for j in range(1, n):
        if i < len(tabla[j]):
            line += f"{tabla[j][i]:<15.7f}"
        else:
            line += f"{'':<15}"
    print(line)

print("\n--- COEFICIENTES DEL POLINOMIO DE NEWTON ---")
# Los coeficientes son la primera diagonal: tabla[j][0]
coeficientes = [diffs[0] for diffs in tabla]
for i, c in enumerate(coeficientes):
    print(f"c{i} (f[x0...xi]): {c:.7f}")

# 3. CONSTRUCCIÓN DEL POLINOMIO (DEMOSTRACIÓN EVALUACIÓN)
x_test = 1.15 # Ejemplo de evaluación
y_interpolado = polinomio_newton_eval(x_points, tabla, x_test)
print(f"\n--- EVALUACIÓN DEL POLINOMIO ---")
print(f"El valor interpolado en x = {x_test} es: {y_interpolado:.7f}")