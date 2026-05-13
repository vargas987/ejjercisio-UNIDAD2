def newton_interpolation(x, y, x_eval):
    """
    Interpolación polinómica de Newton con diferencias divididas
    x : lista de valores conocidos de x
    y : lista de valores conocidos de y
    x_eval : valor donde se quiere interpolar
    """
    n = len(x)
    # Copia de y para ir calculando diferencias divididas
    coef = y.copy()

    # Cálculo de diferencias divididas
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i] - coef[i-1]) / (x[i] - x[i-j])

    # Evaluación del polinomio de Newton
    P = coef[0]
    mult = 1
    for i in range(1, n):
        mult *= (x_eval - x[i-1])
        P += coef[i] * mult

    return P, coef

def construir_polinomio_newton(x, coef):
    """
    Construye la representación del polinomio de Newton
    """
    terminos = [f"{coef[0]:.1f}"]
    
    if len(x) > 1:
        terminos.append(f"{coef[1]:.6f}(x - {x[0]})")
    
    if len(x) > 2:
        terminos.append(f"{coef[2]:.6f}(x - {x[0]})(x - {x[1]})")
    
    if len(x) > 3:
        terminos.append(f"{coef[3]:.6f}(x - {x[0]})(x - {x[1]})(x - {x[2]})")
    
    return " + ".join(terminos)

# ------------------------------
# DATOS DEL PROBLEMA: Presión (atm) vs Temperatura (°C)
presiones = [1, 5, 20, 40]
temperaturas = [56.5, 113, 181, 214.5]

# Punto a interpolar
presion_interpolar = 2

print("INTERPOLACIÓN POLINOMIAL DE NEWTON")
print("=" * 50)
print(f"Datos de entrada:")
print(f"Presiones (atm): {presiones}")
print(f"Temperaturas (°C): {temperaturas}")
print(f"Presión a interpolar: {presion_interpolar} atm")
print()

# a) Para n = 1 (interpolación lineal)
resultado_n1, coef_n1 = newton_interpolation(presiones[:2], temperaturas[:2], presion_interpolar)
polinomio_n1 = construir_polinomio_newton(presiones[:2], coef_n1)

print("a) Para n = 1")
print(f"   p(x) = {polinomio_n1}")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p({presion_interpolar}) = {resultado_n1:.1f} °C")
print()

# b) Para n = 2 (interpolación cuadrática)
resultado_n2, coef_n2 = newton_interpolation(presiones[:3], temperaturas[:3], presion_interpolar)
polinomio_n2 = construir_polinomio_newton(presiones[:3], coef_n2)

print("b) Para n = 2")
print(f"   p₂(x) = {polinomio_n2}")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p₂({presion_interpolar}) = {resultado_n2:.1f} °C")
print()

# c) Para n = 3 (interpolación cúbica)
resultado_n3, coef_n3 = newton_interpolation(presiones, temperaturas, presion_interpolar)
polinomio_n3 = construir_polinomio_newton(presiones, coef_n3)

print("c) Para n = 3")
print(f"   p₃(x) = {polinomio_n3}")
print(f"   Si x = {presion_interpolar}, f({presion_interpolar}) = p₃({presion_interpolar}) = {resultado_n3:.1f} °C")
print()

# Construcción de la tabla de diferencias divididas
print("TABLA DE DIFERENCIAS DIVIDIDAS")
print("=" * 50)
print("Puntos | P(atm) | T(°C) | Primera | Segunda | Tercera")
print("-" * 50)

# Calcular todas las diferencias divididas para la tabla
n = len(presiones)
diferencias = [[0 for _ in range(n)] for _ in range(n)]

# Inicializar primera columna con temperaturas
for i in range(n):
    diferencias[i][0] = temperaturas[i]

# Calcular diferencias divididas
for j in range(1, n):
    for i in range(n - j):
        diferencias[i][j] = (diferencias[i+1][j-1] - diferencias[i][j-1]) / (presiones[i+j] - presiones[i])

# Mostrar tabla
for i in range(n):
    fila = f"{i:6} | {presiones[i]:6} | {temperaturas[i]:6.1f} |"
    for j in range(1, n - i):
        if j == 1:
            fila += f" {diferencias[i][j]:7.3f} |"
        elif j == 2:
            fila += f" {diferencias[i][j]:7.5f} |"
        elif j == 3:
            fila += f" {diferencias[i][j]:7.5f}"
    print(fila)

print()
print("RESUMEN DE RESULTADOS")
print("=" * 50)
print(f"Para una presión de {presion_interpolar} atm, la temperatura interpolada es:")
print(f"• Interpolación lineal (n=1): {resultado_n1:.1f} °C")
print(f"• Interpolación cuadrática (n=2): {resultado_n2:.1f} °C")
print(f"• Interpolación cúbica (n=3): {resultado_n3:.1f} °C")