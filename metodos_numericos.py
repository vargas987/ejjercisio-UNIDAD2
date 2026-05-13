import numpy as np

# =========================================================
# DEFINICIÓN DE FUNCIONES DEL MÓDULO metodos_numericos
# =========================================================

def composite_trapezoid(f, a, b, n):
    """
    Implementación del Método Trapezoidal Compuesto.
    I = (h/2) * [f(a) + 2 * sum(f(xi)) + f(b)]
    """
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    
    # Evaluar la función en todos los puntos
    y = f(x)
    
    # Sumar los puntos intermedios (multiplicados por 2)
    # y[1:-1] excluye el primer (f(a)) y el último (f(b)) elemento
    suma_intermedia = np.sum(y[1:-1])
    
    # Aplicar la fórmula
    integral = (h / 2) * (y[0] + 2 * suma_intermedia + y[-1])
    return integral

def error_real(V_V, V_A):
    """
    Calcula el error real absoluto entre el valor verdadero y el aproximado.
    """
    return np.abs(V_V - V_A)

def error_porcentual(V_V, V_A):
    """
    Calcula el error porcentual absoluto.
    """
    return np.abs((V_V - V_A) / V_V) * 100

# Asegúrate de que este archivo, metodos_numericos.py, solo contenga
# las definiciones de las funciones y no intente importarse a sí mismo.

# =========================================================
# FIN DEL MÓDULO
# =========================================================
import sys
import io
from scipy import integrate

# Configurar salida UTF-8 para Windows (si es necesario)
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def f1(x):
    """Función para el Ejercicio 1: f(x) = 3x^2 * sin^5(x)"""
    # El ejercicio 1 original que me mostraste tenía límites [π, 2π].
    # El último código que mostraste tenía [π/4, 2π]. Usaremos el último: [π/4, 2π].
    return 3 * x**2 * np.sin(x)**5

def main_ejercicio_1():
    """Ejecuta la solución del Ejercicio 1"""
    print("=" * 70)
    print("EJECUCIÓN DEL MÓDULO metodos_numericos - EJERCICIO 1")
    print("=" * 70)
    
    a = np.pi / 4
    b = 2 * np.pi
    n = 8
    
    # I. Valor verdadero (V_V) usando la integración de Scipy (quad)
    valor_verdadero, _ = integrate.quad(f1, a, b)
    
    # II. Valor aproximado (V_A) usando la función composite_trapezoid
    valor_aproximado = composite_trapezoid(f1, a, b, n)
    
    # Cálculo de errores
    error_abs = error_real(valor_verdadero, valor_aproximado)
    error_pct = error_porcentual(valor_verdadero, valor_aproximado)
    
    print(f"\nIntegral: ∫[{a:.4f}, {b:.4f}] (3x² sin⁵(x)) dx, con n={n}")
    print("\n" + "-" * 40)
    print(f"I. Valor Verdadero (V_V):    {valor_verdadero:.10f}")
    print(f"II. Valor Aproximado (V_A):  {valor_aproximado:.10f}")
    print("-" * 40)
    print(f"Error Absoluto (E_R):        {error_abs:.10f}")
    print(f"Error Porcentual (%E):       {error_pct:.6f}%")
    print("=" * 70)

# Este bloque asegura que la función main_ejercicio_1() se ejecute solo cuando
# se corre este archivo directamente (no cuando es importado).
if __name__ == "__main__":
    main_ejercicio_1()