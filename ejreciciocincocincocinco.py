import numpy as np
x_data = np.array([1, 2, 3, 5, 7, 8])
y_data = np.array([3, 6, 19, 99, 291, 444])
x_interpolar = 4

def newton_interpolacion(x_base, y_base, x_target, order):
   
    n = len(x_base)
    diferencia_tabla = np.zeros((n, n))
    diferencia_tabla[:, 0] = y_base

    for j in range(1, n):
        for i in range(n - j):
            diferencia_tabla[i, j] = (diferencia_tabla[i+1, j-1] - diferencia_tabla[i, j-1]) / (x_base[i+j] - x_base[i])

    coeficientes = diferencia_tabla[0, :order + 1]

    interpolar_valor = coeficientes[0]
    producto_terminado = 1.0

    for i in range(1, order + 1):
        producto_terminado *= (x_target - x_base[i-1])
        interpolar_valor += coeficientes[i] * producto_terminado
        
    return interpolar_valor, coeficientes

x_1 = x_data[2:4]  
y_1 = y_data[2:4]  
x_2 = x_data[1:4]  
y_2 = y_data[1:4]  
x_3 = x_data[1:5]  
y_3 = y_data[1:5] 
x_4 = x_data[0:5]  
y_4 = y_data[0:5]  

resultados = {}
P1, c1 = newton_interpolacion(x_1, y_1, x_interpolar, 1)
resultados['Orden 1'] = P1

P2, c2 = newton_interpolacion(x_2, y_2, x_interpolar, 2)
resultados['Orden 2'] = P2

P3, c3 = newton_interpolacion(x_3, y_3, x_interpolar, 3)
resultados['Orden 3'] = P3

P4, c4 = newton_interpolacion(x_4, y_4, x_interpolar, 4)
resultados['Orden 4'] = P4

print(f"--- Cálculo de f({x_interpolar}) con Polinomios de Newton ---")
print("Puntos base utilizados para la interpolación centrada:")
print(f"Orden 1: {x_1}")
print(f"Orden 2: {x_2}")
print(f"Orden 3: {x_3}")
print(f"Orden 4: {x_4}")
print("-" * 60)

for order, value in resultados.items():
    print(f"Resultado P({x_interpolar}) {order}: {value:.6f}")

print("-" * 60)

x_full = x_data
y_full = y_data
n_full = len(x_full)
try:
   
    P5_temp, c5 = newton_interpolacion(x_full, y_full, x_interpolar, 5)
    
    print(f" Division Orden 4 (f[x0,..,x4]): {c5[4]:.6f}")
    print(f" Division Orden 5 (f[x0,..,x5]): {c5[5]:.6f}")
    
    if abs(c5[5]) < 1e-9:
        conclusion = "Dado Dividida  Orden 5  (esencialmente) cero,datos generados POLINOMIO  ORDEN 4."
    else:
        conclusion = "La Diferencia Dividida Orden 5 no es 0, por lo que el polinomio generador es de ORDEN 5 O SUPERIOR."
        
except IndexError:
    conclusion = "Si 6 puntos para calcular la diferencia dividida de orden 5. Se asume que el grado de los datos es N-1."

print(f":\n{conclusion}")