import math

def f(x):
    return 2 * math.sin(x) - (x**2) / 10

def f1(x): 
    return 2 * math.cos(x) - (x / 5)

def f2(x): 
    return -2 * math.sin(x) - 0.2

def newton_opt(f, f1, f2, x0, tol=1e-5, max_iter=20):
    print(f"{'i':<3}{'x_i':>10}{'f(x_i)':>15}{'f\'(x_i)':>15}{'f\'\'(x_i)':>15}{'x_{i+1}':>15}")
    print("-"*70)

    for i in range(1, max_iter + 1):
        fx = f(x0)
        f1x = f1(x0)
        f2x = f2(x0)

        if f2x == 0:
            print("Error: derivada segunda nula.")
            break

        x1 = x0 - f1x / f2x 
        print(f"{i:<3}{x0:>10.6f}{fx:>15.6f}{f1x:>15.6f}{f2x:>15.6f}{x1:>15.6f}")

        if abs(x1 - x0) < tol:
            print("\nConvergencia alcanzada.")
            break

        x0 = x1

    return x1

x_inicial = 1.0
x_opt = newton_opt(f, f1, f2, x_inicial)

print(f"\nEl valor óptimo (máximo) se encuentra en x = {x_opt:.6f}")
print(f"f(x) = {f(x_opt):.6f}")