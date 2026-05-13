def newton_divided_diff(x_points, y_points, x_eval):

    n = len(x_points)

    coef = [y for y in y_points]

    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
       
            coef[i] = (coef[i] - coef[i-1]) / (x_points[i] - x_points[i-j])

    
    P = coef[n-1] 

    
    for i in range(n - 2, -1, -1):
        
        P = P * (x_eval - x_points[i]) + coef[i]

    return P


x_points = [1, 2, 3]    # Valores de x
y_points = [1, 4, 9]    # f(x) = x^2
x_eval = 2.5

resultado = newton_divided_diff(x_points, y_points, x_eval)
print("Interpolación en x =", x_eval, "es:", resultado)