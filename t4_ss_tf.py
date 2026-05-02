#Script 1: Respuesta transitoria usando librería 'control' 


import numpy as np
import matplotlib.pyplot as plt
import control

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

# Sistema en espacio de estados
sys_ss = control.ss(A, B, C, D)
sys_vc = sys_ss[0, 0]
sys_il = sys_ss[1, 0]

# Respuesta con modelo en espacio de estados
fig1, axs = plt.subplots(2, 2, figsize=(10, 7))
fig1.suptitle('Respuesta transitoria — Modelo en Espacio de Estados', fontsize=13)

T1, y1 = control.step_response(sys_vc)
axs[0, 0].plot(T1, y1, color='steelblue')
axs[0, 0].set_title('Escalón  $V_C$  (SS)')
axs[0, 0].set_xlabel('Tiempo [s]')
axs[0, 0].set_ylabel('$V_C$ [V]')
axs[0, 0].grid(True)

T2, y2 = control.step_response(sys_il)
axs[0, 1].plot(T2, y2, color='steelblue')
axs[0, 1].set_title('Escalón  $i_L$  (SS)')
axs[0, 1].set_xlabel('Tiempo [s]')
axs[0, 1].set_ylabel('$i_L$ [A]')
axs[0, 1].grid(True)

T3, y3 = control.impulse_response(sys_vc)
axs[1, 0].plot(T3, y3, color='darkorange')
axs[1, 0].set_title('Impulso  $V_C$  (SS)')
axs[1, 0].set_xlabel('Tiempo [s]')
axs[1, 0].set_ylabel('$V_C$ [V]')
axs[1, 0].grid(True)

T4, y4 = control.impulse_response(sys_il)
axs[1, 1].plot(T4, y4, color='darkorange')
axs[1, 1].set_title('Impulso  $i_L$  (SS)')
axs[1, 1].set_xlabel('Tiempo [s]')
axs[1, 1].set_ylabel('$i_L$ [A]')
axs[1, 1].grid(True)

plt.tight_layout()
plt.savefig('fig_python_ss.png', dpi=150, bbox_inches='tight')

# ── Conversión a función de transferencia ────────────────────────────────────
sys_tf = control.tf(sys_ss)
tf_vc  = sys_tf[0, 0]
tf_il  = sys_tf[1, 0]

print("Función de transferencia Vc/U:\n", tf_vc)
print("Función de transferencia iL/U:\n", tf_il)

# ── Figura 2: Respuesta con modelo TF ───────────────────────────────────────
fig2, axs2 = plt.subplots(2, 2, figsize=(10, 7))
fig2.suptitle('Respuesta transitoria — Función de Transferencia', fontsize=13)

T5, y5 = control.step_response(tf_vc)
axs2[0, 0].plot(T5, y5, color='steelblue')
axs2[0, 0].set_title('Escalón  $V_C$  (TF)')
axs2[0, 0].set_xlabel('Tiempo [s]')
axs2[0, 0].set_ylabel('$V_C$ [V]')
axs2[0, 0].grid(True)

T6, y6 = control.step_response(tf_il)
axs2[0, 1].plot(T6, y6, color='steelblue')
axs2[0, 1].set_title('Escalón  $i_L$  (TF)')
axs2[0, 1].set_xlabel('Tiempo [s]')
axs2[0, 1].set_ylabel('$i_L$ [A]')
axs2[0, 1].grid(True)

T7, y7 = control.impulse_response(tf_vc)
axs2[1, 0].plot(T7, y7, color='darkorange')
axs2[1, 0].set_title('Impulso  $V_C$  (TF)')
axs2[1, 0].set_xlabel('Tiempo [s]')
axs2[1, 0].set_ylabel('$V_C$ [V]')
axs2[1, 0].grid(True)

T8, y8 = control.impulse_response(tf_il)
axs2[1, 1].plot(T8, y8, color='darkorange')
axs2[1, 1].set_title('Impulso  $i_L$  (TF)')
axs2[1, 1].set_xlabel('Tiempo [s]')
axs2[1, 1].set_ylabel('$i_L$ [A]')
axs2[1, 1].grid(True)

plt.tight_layout()
plt.savefig('fig_python_tf.png', dpi=150, bbox_inches='tight')

plt.show()
