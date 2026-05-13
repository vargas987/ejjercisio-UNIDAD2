
import numpy as np
import pandas as pd

x1 = np.array([0,0,1,2,0,1,2,2,1], dtype=float)
x2 = np.array([0,2,2,4,4,6,6,2,1], dtype=float)
y  = np.array([14,21,11,12,23,23,14,6,11], dtype=float)


df = pd.DataFrame({'x1': x1, 'x2': x2, 'y': y})
print("\nDatos (x1, x2, y):")
print(df.to_string(index=False))

n = len(y)
X = np.column_stack((np.ones(n), x1, x2))  
XtX = X.T @ X
try:
    XtX_invtervalo = np.linalg.inv(XtX)
except np.linalg.LinAlgError:
    XtX_invtervalo = np.linalg.pinv(XtX)  
Xty = X.T @ y
beta = XtX_invtervalo @ Xty  

y_hat = X @ beta
residuales = y - y_hat

SST = np.sum((y - np.mean(y))**2)    
SSR = np.sum((y_hat - np.mean(y))**2) 
SSE = np.sum(residuales**2)           

p = X.shape[1]         
diferencia_residuales = n - p
s_e = np.sqrt(SSE / diferencia_residuales)

var_beta = s_e**2 * XtX_invtervalo
se_beta = np.sqrt(np.diag(var_beta))


t_estadisticos = beta / se_beta

p_valor = None
try:
    from scipy import stats
   
    p_valor = 2 * (1 - stats.t.cdf(np.abs(t_estadisticos), diferencia_residuales))
except Exception:
    
    p_valor = None


R2 = SSR / SST
R = np.corrcoef(y, y_hat)[0,1]


print("\nCoeficientes (modelo: y = b0 + b1*x1 + b2*x2):")
print(f"  b0 (Interceptor) : {beta[0]:.6f}")
print(f"  b1 (x1)        : {beta[1]:.6f}")
print(f"  b2 (x2)        : {beta[2]:.6f}")

print("\nErrores estándar de los coeficientes:")
print(f"  se(b0): {se_beta[0]:.6f}")
print(f"  se(b1): {se_beta[1]:.6f}")
print(f"  se(b2): {se_beta[2]:.6f}")

print("\nEstadísticos t (coeficientes / se):")
print(f"  t(b0): {t_estadisticos[0]:.6f}")
print(f"  t(b1): {t_estadisticos[1]:.6f}")
print(f"  t(b2): {t_estadisticos[2]:.6f}")

if p_valor is not None:
    print("\nP-values (pruebas t bilaterales):")
    print(f"  p(b0): {p_valor[0]:.6f}")
    print(f"  p(b1): {p_valor[1]:.6f}")
    print(f"  p(b2): {p_valor[2]:.6f}")
else:
    print("\nNotap-values.")
    print("bien hecho")

print("\nMedidas de ajuste:")
print(f"  SSE (suma residuos^2) : {SSE:.6f}")
print(f"  SST (suma total)      : {SST:.6f}")
print(f"  SSR (explicada)       : {SSR:.6f}")
print(f"  df residuales         : {diferencia_residuales}")
print(f"  Error estándar (s_e)  : {s_e:.6f}")
print(f"  R^2                   : {R2:.6f}")
print(f"  R (correlación)       : {R:.6f}")

out_df = pd.DataFrame({
    'y_obs': y,
    'y_hat': np.round(y_hat,6),
    'residuo': np.round(residuales,6)
})
print("\nObservados vs Predichos y residuos:")
print(out_df.to_string(index=False))

out_df.to_csv("residuos.csv", index=False)
print("\nTabla 'residuos.csv' datos.")
