"""
  1. Genera una señal arbitraria (dos escalones) y la guarda en 'senal_arbitraria.csv'
  2. Carga el CSV
  3. Aplica integración por secciones
  4. Grafica la entrada y la respuesta
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.integrate import solve_ivp

# Parámetros del circuito
R   = 100
L   = 0.1
Cap = 1e-6

A = np.array([[0,      1/Cap],
              [-1/L,  -R/L ]])
B = np.array([[0   ],
              [1/L ]])
C = np.array([[1, 0],
              [0, 1]])
D = np.array([[0],
              [0]])

# Generar señal arbitraria (dos escalones) y guardar en CSV
dt   = 1e-4
t_total = 0.05
t_vec = np.arange(0, t_total + dt, dt)
N = len(t_vec)

u_arb = np.zeros(N)
u_arb[t_vec >= 0.015] = 10.0
u_arb[t_vec >= 0.030] =  5.0

df_out = pd.DataFrame({'tiempo_s': t_vec, 'voltaje_V': u_arb})
df_out.to_csv('senal_arbitraria.csv', index=False)
print("CSV generado: senal_arbitraria.csv  ({} puntos)".format(N))

# Cargar la señal desde CSV
df   = pd.read_csv('senal_arbitraria.csv')
t_u  = df['tiempo_s'].values
u    = df['voltaje_V'].values
N    = len(t_u)

# Integración por tramos con solve_ivp
def model_rlc(t, x, u_val):
    return A @ x + (B.flatten() * u_val)

X_out = np.zeros((2, N))
x_curr = np.zeros(2)
X_out[:, 0] = x_curr

for k in range(1, N):
    u_k = u[k]
    sol = solve_ivp(
        fun    = lambda t, x: model_rlc(t, x, u_k),
        t_span = (t_u[k-1], t_u[k]),
        y0     = x_curr,
        method = 'RK45',
        dense_output = False
    )
    x_curr = sol.y[:, -1]
    X_out[:, k] = x_curr

Y_out = C @ X_out + D * u

# Visualización
fig, axs = plt.subplots(3, 1, figsize=(10, 9))
fig.suptitle('Respuesta del sistema RLC a señal arbitraria (CSV + solve_ivp)', fontsize=13)

axs[0].step(t_u, u, color='gray', where='post')
axs[0].set_title('Señal de entrada $u(t)$ — cargada desde CSV')
axs[0].set_xlabel('Tiempo [s]')
axs[0].set_ylabel('$u$ [V]')
axs[0].set_ylim(-0.5, 12)
axs[0].grid(True)

axs[1].plot(t_u, Y_out[0, :], color='steelblue')
axs[1].set_title('Respuesta $V_C(t)$')
axs[1].set_xlabel('Tiempo [s]')
axs[1].set_ylabel('$V_C$ [V]')
axs[1].grid(True)

axs[2].plot(t_u, Y_out[1, :], color='darkorange')
axs[2].set_title('Respuesta $i_L(t)$')
axs[2].set_xlabel('Tiempo [s]')
axs[2].set_ylabel('$i_L$ [A]')
axs[2].grid(True)

plt.tight_layout()
plt.savefig('fig_python_arb_response.png', dpi=150, bbox_inches='tight')
plt.show()
