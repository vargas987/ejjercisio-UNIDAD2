import numpy as np

# =========================================================
# FUNCIONES PARA INTEGRACIÓN (EJERCICIO 2)
# =========================================================

def composite_simpson(f, a, b, n):
    """
    Implementación del Método de Simpson 1/3 Compuesto (n debe ser par).
    I = (h/3) * [f(a) + 4*sum(f_impares) + 2*sum(f_pares) + f(b)]
    """
    if n % 2 != 0:
        # Esto lanzará un error si n no es par, como lo requiere Simpson 1/3
        raise ValueError("El número de subintervalos 'n' debe ser par para Simpson 1/3.")
    
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    # Suma para coeficientes 4 (índices impares: 1, 3, 5...)
    suma_impares = np.sum(y[1:n:2])
    
    # Suma para coeficientes 2 (índices pares: 2, 4, 6...)
    suma_pares = np.sum(y[2:n:2])
    
    # Aplicar la fórmula
    integral = (h / 3) * (y[0] + 4 * suma_impares + 2 * suma_pares + y[-1])
    return integral

# =========================================================
# FUNCIONES PARA DIFERENCIACIÓN (EJERCICIO 3)
# =========================================================

def f3_derivada_exacta(x):
    """
    Primera derivada analítica (exacta) de f(x) = (5 + 4/x^2)^3.
    f'(x) = -24/x^3 * (5 + 4/x^2)^2
    """
    return (-24 / x**3) * (5 + 4 / x**2)**2

def diferencia_adelante_3_puntos(f, x, h):
    """Fórmula de Diferencia Adelante de 3 Puntos (O(h^2))"""
    # f'(x) ≈ 1/(2h) * [-3f(x) + 4f(x+h) - f(x+2h)]
    return (1 / (2 * h)) * (-3 * f(x) + 4 * f(x + h) - f(x + 2 * h))

def diferencia_atras_3_puntos(f, x, h):
    """Fórmula de Diferencia Atrás de 3 Puntos (O(h^2))"""
    # f'(x) ≈ 1/(2h) * [f(x-2h) - 4f(x-h) + 3f(x)]
    return (1 / (2 * h)) * (f(x - 2 * h) - 4 * f(x - h) + 3 * f(x))

def diferencia_centrada_3_puntos(f, x, h):
    """Fórmula de Diferencia Centrada de 3 Puntos (O(h^2))"""
    # f'(x) ≈ 1/(2h) * [f(x+h) - f(x-h)]
    return (1 / (2 * h)) * (f(x + h) - f(x - h))