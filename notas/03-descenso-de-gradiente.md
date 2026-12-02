# Cap. 3 — Descenso de gradiente

Video: [Gradient Descent, Step-by-Step (StatQuest)](https://www.youtube.com/watch?v=sDv4f4s2SB8)

## La idea en una frase

**Bajar la montaña a pasitos, y los pasitos se achican solos a medida que llegás al fondo.**

## Los 3 conceptos

### 1. Pendiente (derivada)
Dice **para dónde** bajar y **qué tan empinado** está. Lejos del fondo: empinado. Cerca del fondo: casi plano.

### 2. Step size (tamaño del paso)
Cuánto se gira la perilla en cada paso:

```
step size = pendiente × learning rate
```

- **Learning rate:** número chico que elegís vos (ej: 0.1). Es el freno para no pasarte de largo.
- Como el paso depende de la pendiente: **lejos del fondo, pasos grandes; cerca del fondo, pasos chiquitos.** Se frena solo.

### 3. Gradiente
Con **varias perillas** (ej: ordenada al origen y pendiente de una recta) se calcula una pendiente para cada una.
**Gradiente = la lista de pendientes de todas las perillas juntas.**

## El ciclo

![Ciclo de entrenamiento](../diagramas/ciclo-entrenamiento.svg)

1. Perillas en cualquier valor.
2. Calcular la pendiente del error para cada perilla.
3. Step size = pendiente × learning rate.
4. Nueva perilla = perilla vieja − step size.
5. Repetir hasta que el paso sea muy chico (< 0.001) o hasta un máximo de intentos (1000).

## Analogía

Bajar una montaña con los ojos vendados:

| Concepto | En la montaña |
|----------|---------------|
| Pendiente | Sentir con el pie hacia dónde baja y cuánto |
| Learning rate | Qué tan largo es tu paso. Muy largo: te pasás del valle. Muy corto: tardás una eternidad |
| Step size | El paso que das de verdad: zancadas donde está empinado, pasitos donde está plano |
| Gradiente | Sentir la inclinación en todas las direcciones a la vez |
| Parar | Cuando los pasos son tan chicos que casi no te movés |

## ¿Por qué no despejar directo dónde la pendiente es 0?

Con una recta se puede. Con una red neuronal la cuenta es imposible de despejar. El descenso de gradiente funciona **siempre**, por eso se usa.

## Bonus: stochastic gradient descent

En vez de usar todos los datos en cada paso, se usa una parte al azar. Más rápido cuando hay millones de datos.

## Código

[`codigo/03_descenso_de_gradiente.py`](../codigo/03_descenso_de_gradiente.py): ajusta una recta a los 3 puntos del video, primero con una perilla y después con dos (gradiente).
