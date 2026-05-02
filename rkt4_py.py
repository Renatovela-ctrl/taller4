
#Script 2: Resolución numérica manual con Runge-Kutta 4 (equivalente a rkt4.m)

import numpy as np
import matplotlib.pyplot as plt

# Parámetros del circuito
R   = 100
L   = 0.1
Cap = 1e-6

# Matrices del espacio de estados
A = np.array([[0,      1/Cap],
              [-1/L,  -R/L ]])

B = np.array([[0   ],
              [1/L ]])

C = np.array([[1, 0],
              [0, 1]])

D = np.array([[0],
              [0]])

# Configuración de simulación
ts = 0.015
dt = 1e-6
t  = np.arange(0, ts + dt, dt)
N  = len(t)

# Función del modelo
def model_rlc(x, u):
    return A @ x + (B * u).squeeze()

# Integrador Runge-Kutta 4
def rk4_step(f, x, u, dt):
    k1 = f(x, u)
    k2 = f(x + 0.5 * dt * k1, u)
    k3 = f(x + 0.5 * dt * k2, u)
    k4 = f(x + dt * k3, u)
    return x + (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)

# Condiciones iniciales
x0 = np.zeros(2)

# Respuesta al escalón unitario
u_step = 1.0
X_step = np.zeros((2, N))
X_step[:, 0] = x0

for k in range(N - 1):
    X_step[:, k+1] = rk4_step(model_rlc, X_step[:, k], u_step, dt)

Y_step = C @ X_step + D * u_step

# Respuesta al impulso
u_imp = np.zeros(N)
u_imp[0] = 1.0 / dt

X_imp = np.zeros((2, N))
X_imp[:, 0] = x0

for k in range(N - 1):
    X_imp[:, k+1] = rk4_step(model_rlc, X_imp[:, k], u_imp[k], dt)

Y_imp = C @ X_imp

# Visualización
fig, axs = plt.subplots(2, 2, figsize=(10, 7))
fig.suptitle('Resolución RK4 — Circuito RLC en Espacio de Estados', fontsize=13)

axs[0, 0].plot(t, Y_step[0, :], color='steelblue')
axs[0, 0].set_title('Escalón  $V_C$  (RK4)')
axs[0, 0].set_xlabel('Tiempo [s]')
axs[0, 0].set_ylabel('$V_C$ [V]')
axs[0, 0].grid(True)

axs[0, 1].plot(t, Y_step[1, :], color='steelblue')
axs[0, 1].set_title('Escalón  $i_L$  (RK4)')
axs[0, 1].set_xlabel('Tiempo [s]')
axs[0, 1].set_ylabel('$i_L$ [A]')
axs[0, 1].grid(True)

axs[1, 0].plot(t, Y_imp[0, :], color='darkorange')
axs[1, 0].set_title('Impulso  $V_C$  (RK4)')
axs[1, 0].set_xlabel('Tiempo [s]')
axs[1, 0].set_ylabel('$V_C$ [V]')
axs[1, 0].grid(True)

axs[1, 1].plot(t, Y_imp[1, :], color='darkorange')
axs[1, 1].set_title('Impulso  $i_L$  (RK4)')
axs[1, 1].set_xlabel('Tiempo [s]')
axs[1, 1].set_ylabel('$i_L$ [A]')
axs[1, 1].grid(True)

plt.tight_layout()
plt.savefig('fig_python_rk4.png', dpi=150, bbox_inches='tight')
plt.show()
