"""
Cap. 2 — Regla de la cadena, residuales y descenso de gradiente

Idea: ajustar UNA perilla (el sesgo final b3 de la red del cap. 1) desde un valor
cualquiera, usando la derivada del error. La derivada se calcula con la regla de la cadena:

    perilla (b3) -> predicción -> residual -> error

Correr:  python codigo/02_regla_de_la_cadena.py
"""

import numpy as np


def softplus(x):
    return np.log(1 + np.exp(x))


# --- 1) Regla de la cadena con números simples ---------------------------------
cm_por_kilo = 2.0       # cada kilo más -> 2 cm más
talle_por_cm = 0.25     # cada cm más -> 0.25 más de talle
print("Regla de la cadena: talle por kilo =", cm_por_kilo, "×", talle_por_cm,
      "=", cm_por_kilo * talle_por_cm, "\n")


# --- 2) Entrenar una perilla con descenso de gradiente --------------------------
w1, b1 = -34.4, 2.14
w2, b2 = -2.52, 1.29
w3, w4 = -1.30, 2.28

dosis = np.array([0.0, 0.5, 1.0])
real = np.array([0.0, 1.0, 0.0])


def prediccion(b3):
    return softplus(dosis * w1 + b1) * w3 + softplus(dosis * w2 + b2) * w4 + b3


def error(b3):
    residuales = real - prediccion(b3)
    return np.sum(residuales ** 2)   # suma de residuales al cuadrado (SSR)


def derivada_error(b3):
    # Regla de la cadena, eslabón por eslabón:
    #   d(error)/d(residual)      = 2 × residual
    #   d(residual)/d(predicción) = -1
    #   d(predicción)/d(b3)       = 1
    residuales = real - prediccion(b3)
    return np.sum(2 * residuales * -1 * 1)


b3 = 0.0                  # arrancamos con la perilla en cualquier lado
paso = 0.1                # qué tan grande es cada pasito (learning rate)

print(" iter |   b3   |  error  | pendiente")
for i in range(15):
    pendiente = derivada_error(b3)
    print(f"  {i:2d}  | {b3:6.3f} | {error(b3):7.4f} | {pendiente:8.4f}")
    if abs(pendiente) < 0.0001:      # piso plano: llegamos al fondo
        break
    b3 = b3 - paso * pendiente       # bajamos en contra de la pendiente

print(f"\nValor encontrado: b3 ≈ {b3:.2f}  (en el video: -0.58)")
