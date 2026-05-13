

import sys
import io


if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np
import math
from metodos_numericos import composite_simpson, error_real

def main():
    """Solución del Ejercicio 2: Método Simpson 1/3"""
    print("=" * 70)
    print("EJERCICIO 2: Método Simpson 1/3")
    print("=" * 70)
    print("\nIntegral: ∫[0, 1] (3-2x)^(-1/2) dx = ∫[0, 1] dx/√(3-2x)")
    print("=" * 70)
   
    def f(x):
        return 1 / np.sqrt(3 - 2*x)
    
    
    a = 0
    b = 1
    
   
    print("\n" + "-" * 70)
    print("I. VALOR EXACTO DE LA INTEGRAL")
    print("-" * 70)
    
    
    valor_exacto = math.sqrt(3) - 1
    print(f"\nSolución analítica:")
    print(f"  ∫[0,1] (3-2x)^(-1/2) dx = √3 - 1")
    print(f"\nValor exacto: {valor_exacto:.15f}")
    
    print("\n" + "-" * 70)
    print("II. VALOR APROXIMADO POR EL MÉTODO DE SIMPSON 1/3 (n=8)")
    print("-" * 70)
    
    n = 8
    valor_aproximado = composite_simpson(f, a, b, n)
    print(f"\nValor aproximado (Simpson 1/3, n={n}): {valor_aproximado:.15f}")
    
    h = (b - a) / n
    print(f"\nDetalles del cálculo:")
    print(f"  Número de subintervalos: n = {n} (par, requerido para Simpson)")
    print(f"  Tamaño del paso: h = (b-a)/n = {h:.6f}")
    print(f"  Puntos de evaluación: {n+1}")
    
    
    print(f"\n  Puntos de evaluación:")
    for i in range(n + 1):
        x_i = a + i * h
        coef = 1 if (i == 0 or i == n) else (4 if i % 2 == 1 else 2)
        print(f"    x_{i} = {x_i:.6f}, f(x_{i}) = {f(x_i):.10f}, coeficiente = {coef}")
    
    
    print("\n" + "-" * 70)
    print("III. ERROR REAL")
    print("-" * 70)
    
    error_real_val = error_real(valor_exacto, valor_aproximado)
    print(f"\nError real: |valor_exacto - valor_aproximado|")
    print(f"Error real: {error_real_val:.15f}")
    
    
    print("\n" + "-" * 70)
    print("IV. ERROR ESTIMADO (FÓRMULA DE SIMPSON)")
    print("-" * 70)
    
   
    f4_max = 105 / (3**(9/2))
    error_estimado = abs((b - a) * h**4 / 180 * f4_max)
    
    print(f"\nFórmula del error estimado:")
    print(f"  E_S = |(b-a)h⁴/(180) * f⁽⁴⁾(ξ)|")
    print(f"\nCuarta derivada máxima en [0,1]:")
    print(f"  f⁽⁴⁾(0) = 105/(3^(9/2)) = {f4_max:.10f}")
    print(f"\nError estimado: {error_estimado:.15f}")
    
   
    print("\n" + "-" * 70)
    print("COMPARACIÓN")
    print("-" * 70)
    print(f"  Error real:    {error_real_val:.15f}")
    print(f"  Error estimado: {error_estimado:.15f}")
    print(f"  Ratio:        {error_real_val/error_estimado:.4f}")
    
   
    print("\n" + "=" * 70)
    print("RESUMEN")
    print("=" * 70)
    print(f"I.   Valor exacto:              {valor_exacto:.15f}")
    print(f"II.  Valor aproximado (n=8):     {valor_aproximado:.15f}")
    print(f"III. Error real:                 {error_real_val:.15f}")
    print(f"IV.  Error estimado (fórmula):  {error_estimado:.15f}")
    print("=" * 70)
    
    return valor_exacto, valor_aproximado, error_real_val, error_estimado

if __name__ == "__main__":
    main()

