def calcular_diferencias_divididas(x_points, y_points):
   
    n = len(x_points)
    # Inicializa la tabla con las diferencias de orden 0 (valores f(x))
    tabla = [list(y_points)]

    # Itera para calcular las diferencias de orden 1 hasta n-1
    for j in range(1, n):
        diferencias_orden_j = []
        # Calcula las diferencias de orden j
        for i in range(n - j):
            
            numerador = tabla[j-1][i+1] - tabla[j-1][i]
            denominador = x_points[i+j] - x_points[i]
            
            diferencia = numerador / denominador
            diferencias_orden_j.append(diferencia)
            
        tabla.append(diferencias_orden_j)
        
    return tabla

# ----------------------------------------------------------------------

def evaluar_polinomio_newton(x_points, tabla_diffs, x_eval):
  
    n = len(x_points)
    # Extrae los coeficientes (primera entrada de cada orden en la tabla)
    coeficientes = [diffs[0] for diffs in tabla_diffs]
    
    # Evaluación del polinomio P_n(x) usando la forma anidada (Horner)
    # Inicializa con el coeficiente de mayor orden
    resultado = coeficientes[n-1] 
    
    # Itera desde el penúltimo coeficiente hasta el primero
    for i in range(n - 2, -1, -1):
        # P_k(x) = c_k + (x - x_k) * P_{k+1}(x)
        resultado = coeficientes[i] + (x_eval - x_points[i]) * resultado
        
    return resultado

# ----------------------------------------------------------------------
# DATOS DEL PROBLEMA
x_points = [1.0, 1.3, 1.6, 1.9, 2.2]
y_points = [0.7651977, 0.6200860, 0.4554022, 0.2818186, 0.1103623]

# 1. CÁLCULO DE LA TABLA
tabla_completa = calcular_diferencias_divididas(x_points, y_points)

# 2. MOSTRAR LA TABLA y COEFICIENTES (para verificar)
print("--- TABLA DE DIFERENCIAS DIVIDIDAS (Diagonal principal son coeficientes) ---")
n = len(x_points)
for i in range(n):
    line = f"x{i}={x_points[i]:.1f} | f(xi)={tabla_completa[0][i]:.7f}"
    
  
    for j in range(1, n):
        if i < len(tabla_completa[j]):
            line += f" | diff{j}={tabla_completa[j][i]:.7f}"
        else:
           
            line += f" | {'':<15}" 
    print(line)
    
print("-" * 75)
coeficientes = [diffs[0] for diffs in tabla_completa]
print("COEFICIENTES DEL POLINOMIO DE NEWTON:", [f"{c:.7f}" for c in coeficientes])


x_evaluar = 1.45 # Puedes cambiar este valor
y_interpolado = evaluar_polinomio_newton(x_points, tabla_completa, x_evaluar)
print("-" * 75)
print(f"VALOR INTERPOLADO en x = {x_evaluar}: {y_interpolado:.7f}")