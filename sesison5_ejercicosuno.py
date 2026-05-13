def lagrange(x_puntos, y_puntos, x_eval):
  
    n = len(x_puntos)
    P = 0  # Inicializa el valor del polinomio interpolante

    for i in range(n):
        # Construcción del polinomio base Li(x)
        Li = 1
        for j in range(n):
            if i != j:
                # Calcula el término (x_eval - x_puntos[j]) / (x_puntos[i] - x_puntos[j])
                Li *= (x_eval - x_puntos[j]) / (x_puntos[i] - x_puntos[j])

        # Sumar al polinomio interpolante: y_puntos[i] * Li
        P += y_puntos[i] * Li

    return P

# --- Ejecución de Ejemplo ---

x_puntos = [1, 2, 3]  # Valores de x conocidos
y_puntos = [1, 4, 9]  # Valores de y conocidos (f(x) = x^2)
x_eval = 2.5          # Punto donde interpolamos

resultado = lagrange(x_puntos, y_puntos, x_eval)
print("Interpolación en x =", x_eval, "es:", resultado)