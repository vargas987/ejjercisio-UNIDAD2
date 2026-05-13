def newton_interpolation(x_points, y_points, x_eval):
    """
    Interpolación polinomial de Newton usando diferencias divididas
    x_points: lista de valores de x conocidos (presiones)
    y_points: lista de valores de y conocidos (temperaturas)
    x_eval: punto donde se quiere interpolar
    """
    n = len(x_points)
    
   
    diff_table = [[0 for _ in range(n)] for _ in range(n)]
    
    
    for i in range(n):
        diff_table[i][0] = y_points[i]
    
    for j in range(1, n):
        for i in range(n - j):
            diff_table[i][j] = (diff_table[i+1][j-1] - diff_table[i][j-1]) / (x_points[i+j] - x_points[i])
    
    
    result = diff_table[0][0]
    product_term = 1
    
    for i in range(1, n):
        product_term *= (x_eval - x_points[i-1])
        result += diff_table[0][i] * product_term
    
    return result, diff_table


presiones = [1, 5, 20, 40]
temperaturas = [56.5, 113, 181, 214.5]


presion_interpolar = 2

print("INTERPOLACIÓN POLINOMIAL DE NEWTON")
print("=" * 50)
print(f"Datos de entrada:")
print(f"Presiones (atm): {presiones}")
print(f"Temperaturas (°C): {temperaturas}")
print(f"Presión a interpolar: {presion_interpolar} atm")
print()


resultado_n1, tabla_n1 = newton_interpolation(presiones[:2], temperaturas[:2], presion_interpolar)
print("a) Para n = 1 (interpolación lineal)")
print(f"   p(x) = {temperaturas[0]} + {tabla_n1[0][1]}(x - {presiones[0]})")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p({presion_interpolar}) = {resultado_n1:.1f} °C")
print()


resultado_n2, tabla_n2 = newton_interpolation(presiones[:3], temperaturas[:3], presion_interpolar)
print("b) Para n = 2 (interpolación cuadrática)")
print(f"   p₂(x) = {temperaturas[0]} + {tabla_n2[0][1]}(x - {presiones[0]}) + {tabla_n2[0][2]}(x - {presiones[0]})(x - {presiones[1]})")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p₂({presion_interpolar}) = {resultado_n2:.1f} °C")
print()


resultado_n3, tabla_n3 = newton_interpolation(presiones, temperaturas, presion_interpolar)
print("c) Para n = 3 (interpolación cúbica)")
print(f"   p₃(x) = {temperaturas[0]} + {tabla_n3[0][1]}(x - {presiones[0]}) + {tabla_n3[0][2]}(x - {presiones[0]})(x - {presiones[1]}) + {tabla_n3[0][3]}(x - {presiones[0]})(x - {presiones[1]})(x - {presiones[2]})")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p₃({presion_interpolar}) = {resultado_n3:.1f} °C")
print()

# Mostrar tabla de diferencias divididas
print("TABLA DE DIFERENCIAS DIVIDIDAS")
print("=" * 50)
print("Puntos | P(atm) | T(°C) | Primera | Segunda | Tercera")
print("-" * 50)
for i in range(len(presiones)):
    row = f"{i:6} | {presiones[i]:6} | {temperaturas[i]:6.1f} |"
    for j in range(1, min(4, len(presiones)-i)):
        if j == 1:
            row += f" {tabla_n3[i][j]:7.3f} |"
        elif j == 2:
            row += f" {tabla_n3[i][j]:7.5f} |"
        elif j == 3:
            row += f" {tabla_n3[i][j]:7.5f}"
    print(row)