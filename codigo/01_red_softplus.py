"""
Cap. 1 — Dentro de la caja negra

Reproduce la red del video: 1 input (dosis), 2 nodos ocultos con softplus, 1 output.
Los pesos y sesgos ya vienen "entrenados" (son los del video).

Correr:  python codigo/01_red_softplus.py
"""

import numpy as np


def softplus(x):
    return np.log(1 + np.exp(x))


# Perillas (pesos y sesgos) del video
w1, b1 = -34.4, 2.14   # input -> nodo oculto 1
w2, b2 = -2.52, 1.29   # input -> nodo oculto 2
w3, w4 = -1.30, 2.28   # nodos ocultos -> salida
b3 = -0.58             # sesgo final


def red(dosis):
    nodo1 = softplus(dosis * w1 + b1)
    nodo2 = softplus(dosis * w2 + b2)
    return nodo1 * w3 + nodo2 * w4 + b3


if __name__ == "__main__":
    # La cuenta de las notas
    x = 0 * w1 + b1
    print(f"Dosis 0, nodo 1: 0 × {w1} + {b1} = {x:.2f}")
    print(f"softplus({x:.2f}) = {softplus(x):.2f}\n")

    # Datos del video: dosis baja (0), media (0.5) y alta (1)
    datos = [(0.0, 0.0), (0.5, 1.0), (1.0, 0.0)]
    print("dosis | real | predicción")
    for dosis, real in datos:
        print(f" {dosis:.1f}  |  {real:.0f}   |   {red(dosis):.2f}")

    # Dibujar el garabato (opcional: necesita matplotlib)
    try:
        import matplotlib.pyplot as plt

        d = np.linspace(0, 1, 200)
        plt.plot(d, softplus(d * w1 + b1) * w3, label="nodo 1 × peso")
        plt.plot(d, softplus(d * w2 + b2) * w4, label="nodo 2 × peso")
        plt.plot(d, red(d), linewidth=3, label="garabato final")
        plt.scatter(*zip(*datos), color="black", zorder=3, label="datos")
        plt.xlabel("dosis")
        plt.ylabel("efectividad")
        plt.legend()
        plt.title("Sumando piezas de softplus")
        plt.show()
    except ImportError:
        print("\n(Instalá matplotlib para ver el gráfico: pip install matplotlib)")
