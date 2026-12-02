"""
Cap. 3 — Descenso de gradiente

Ejemplo del video: ajustar una recta  altura = intercepto + pendiente × peso
a 3 puntos, usando descenso de gradiente.

Parte 1: una sola perilla (intercepto), con la pendiente fija en 0.64.
Parte 2: dos perillas a la vez (intercepto y pendiente) -> gradiente.

Correr:  python codigo/03_descenso_de_gradiente.py
"""

import numpy as np

peso = np.array([0.5, 2.3, 2.9])
altura = np.array([1.4, 1.9, 3.2])

LEARNING_RATE = 0.01
MIN_STEP = 0.001
MAX_PASOS = 5000


def ssr(intercepto, pendiente):
    """Suma de residuales al cuadrado: el error total."""
    residuales = altura - (intercepto + pendiente * peso)
    return np.sum(residuales ** 2)


def derivadas(intercepto, pendiente):
    """Pendiente del error respecto a cada perilla (regla de la cadena)."""
    residuales = altura - (intercepto + pendiente * peso)
    d_intercepto = np.sum(-2 * residuales)
    d_pendiente = np.sum(-2 * peso * residuales)
    return d_intercepto, d_pendiente


# --- Parte 1: una perilla --------------------------------------------------------
print("PARTE 1: solo el intercepto (pendiente fija = 0.64)\n")
print(" paso | intercepto | pendiente del error | step size")

intercepto = 0.0
for paso in range(MAX_PASOS):
    d_int, _ = derivadas(intercepto, 0.64)
    step_size = d_int * 0.1     # learning rate 0.1, como en el video
    if paso < 8 or abs(step_size) < MIN_STEP:
        print(f"  {paso:3d} |   {intercepto:6.3f}   |      {d_int:8.3f}       | {step_size:7.4f}")
    if abs(step_size) < MIN_STEP:
        print("  -> step size < 0.001: llegamos al fondo")
        break
    intercepto -= step_size

print(f"\nIntercepto encontrado: {intercepto:.2f}  (video: 0.95)\n")


# --- Parte 2: dos perillas = gradiente ------------------------------------------
print("PARTE 2: intercepto y pendiente a la vez (gradiente)\n")

intercepto, pendiente = 0.0, 1.0
for paso in range(MAX_PASOS):
    gradiente = derivadas(intercepto, pendiente)      # lista de pendientes
    steps = [g * LEARNING_RATE for g in gradiente]
    if all(abs(s) < MIN_STEP / 10 for s in steps):   # más exigente: dos perillas se empujan entre sí
        break
    intercepto -= steps[0]
    pendiente -= steps[1]

print(f"Pasos: {paso}")
print(f"Intercepto: {intercepto:.2f}  |  Pendiente: {pendiente:.2f}  (video: 0.95 y 0.64)")
print(f"Error final (SSR): {ssr(intercepto, pendiente):.3f}")
