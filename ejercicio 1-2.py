def diferencias_divididas(x_points, y_points):
 
    n = len(x_points)
    
    tabla = [list(y_points)]

    
    for j in range(1, n):
        diferencias_orden_j = []
       
        for i in range(n - j):
           
            numerador = tabla[j-1][i+1] - tabla[j-1][i]
            denominador = x_points[i+j] - x_points[i]
            
            diferencia = numerador / denominador
            diferencias_orden_j.append(diferencia)
            
        tabla.append(diferencias_orden_j)
        
    return tabla

def polinomio_newton_eval(x_points, tabla_diffs, x_eval):
  
    n = len(x_points)
    
    coeficientes = [diffs[0] for diffs in tabla_diffs]
    
    
    resultado = coeficientes[n-1] 
    
    
    for i in range(n - 2, -1, -1):
        resultado = coeficientes[i] + (x_eval - x_points[i]) * resultado
        
    return resultado


x_points = [1.0, 1.3, 1.6, 1.9, 2.2]
y_points = [0.7651977, 0.6200860, 0.4554022, 0.2818186, 0.1103623]

tabla = diferencias_divididas(x_points, y_points)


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


x_test = 1.15 # Ejemplo de evaluación
y_interpolado = polinomio_newton_eval(x_points, tabla, x_test)
print(f"\n--- EVALUACIÓN DEL POLINOMIO ---")
print(f"El valor interpolado en x = {x_test} es: {y_interpolado:.7f}")