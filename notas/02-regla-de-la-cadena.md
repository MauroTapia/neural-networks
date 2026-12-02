# Cap. 2 — Regla de la cadena y residuales

## Cómo se entrena una red (el ciclo)

1. La red arranca con perillas en valores cualquiera.
2. Le pasás los ejemplos y mirás qué predice.
3. Comparás con la respuesta correcta y medís cuánto se equivocó (el **error**).
4. Calculás para qué lado girar cada perilla para que el error baje.
5. Girás un poquito y repetís, hasta que el error casi no baja.

Analogía: afinar una guitarra. No girás la clavija al azar: escuchás, corregís hacia el lado correcto, volvés a escuchar.

## Residuales

- **Residual** = valor real − valor predicho. Si el real es 1 y la red dijo 0.7, el residual es 0.3.
- **Residual al cuadrado:** así los errores negativos no se cancelan con los positivos, y los errores grandes pesan más.
- **Suma de residuales al cuadrado (SSR):** el error total. Es lo que queremos que sea lo más chico posible.

## Derivada = pendiente

Analogía: bajar una montaña de noche con niebla. No ves nada, pero con el pie sentís para dónde baja el piso.

- La **altura** es el error.
- Tu **posición** son los valores de las perillas.
- La **derivada** es la pendiente: si muevo esta perilla un poquito, ¿el error sube o baja?

En el fondo del valle el piso es plano: **la derivada vale 0**. Ese es el mejor valor para la perilla.

> Ojo: lo que se busca que dé 0 es la **derivada** del error, no el residual. Que todos los residuales den 0 casi nunca pasa.

Dar pasitos en la dirección que baja el error se llama **descenso de gradiente**. El "gradiente" es el conjunto de pendientes de todas las perillas.

## Regla de la cadena

**Si A afecta a B, y B afecta a C, el efecto de A sobre C es la multiplicación de los dos efectos.**

Ejemplo:

- Cada kilo más → 2 cm más de altura
- Cada cm más → 0.25 más de talle de zapato
- Cada kilo más → 2 × 0.25 = **0.5** más de talle

Analogía: engranajes. Si el primero hace girar 2 veces al segundo, y el segundo 3 veces al tercero, el primero hace girar 2 × 3 = 6 veces al tercero.

## Para qué sirve en una red

La perilla no toca el error directamente. Hay una cadena en el medio:

```
perilla → nodo → salida → error
```

Se calcula cada eslabón por separado y se multiplican. Eso da la pendiente que dice para dónde girar la perilla.

**Retropropagación** = aplicar la regla de la cadena desde el error hacia atrás, capa por capa, repartiendo "la culpa" del error entre las perillas.

## Resumen

1. Residuales al cuadrado → miden cuánto se equivoca la red
2. Derivada → dice para dónde girar cada perilla
3. Regla de la cadena → permite calcular esa derivada aunque haya capas en el medio
4. Derivada = 0 → la perilla está en su mejor valor

## Pendiente

- [ ] Rever el video con foco en la idea, no en la notación
- [ ] Más adelante: aprender las fórmulas con micrograd y 3Blue1Brown
