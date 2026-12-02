"""
Cap. 4 — ¿Qué hay adentro de una red neuronal?

Respuesta: solo números (pesos y sesgos) y funciones. Ningún dato guardado.

Este script:
1. Guarda la red del cap. 1 en un archivo y muestra que son 7 números.
2. La vuelve a cargar SIN los datos de entrenamiento y predice igual.

Correr:  python codigo/04_que_hay_adentro.py
"""

import json
import os
import tempfile

import numpy as np


def softplus(x):
    return np.log(1 + np.exp(x))


# Todo el "cerebro" de la red: 7 números
red = {
    "w1": -34.4, "b1": 2.14,   # input -> nodo oculto 1
    "w2": -2.52, "b2": 1.29,   # input -> nodo oculto 2
    "w3": -1.30, "w4": 2.28,   # nodos ocultos -> salida
    "b3": -0.58,               # sesgo final
}

# 1) Guardar la red en un archivo
ruta = os.path.join(tempfile.gettempdir(), "mi_red.json")
with open(ruta, "w") as f:
    json.dump(red, f)

print("Contenido completo del archivo de la red:")
print(open(ruta).read())
print(f"\nCantidad de números: {len(red)}")
print(f"Tamaño del archivo: {os.path.getsize(ruta)} bytes\n")


# 2) Cargarla de nuevo. No hay datos de entrenamiento por ningún lado.
with open(ruta) as f:
    p = json.load(f)


def predecir(dosis):
    # La dosis ATRAVIESA la red: se multiplica, se suma, pasa por softplus...
    nodo1 = softplus(dosis * p["w1"] + p["b1"])
    nodo2 = softplus(dosis * p["w2"] + p["b2"])
    return nodo1 * p["w3"] + nodo2 * p["w4"] + p["b3"]
    # ...y al salir, no queda nada guardado.


print("Predicciones con la red cargada (sin datos de entrenamiento):")
for dosis in [0.0, 0.25, 0.5, 0.75, 1.0]:
    print(f"  dosis {dosis:.2f} -> efectividad {predecir(dosis):.2f}")

print("\nIncluso dosis que nunca vio (0.25, 0.75) tienen respuesta:")
print("la red no busca en una tabla, calcula con sus 7 números.")
print("\nOjo: con 0.25 da ~1.87, ¡más que \"funciona del todo\" (1)!")
print("La red solo se ajustó a 3 puntos; entre ellos el garabato puede hacer cualquier cosa.")
print("Que un modelo se porte raro con datos que no vio es un problema central en AI Safety.")
