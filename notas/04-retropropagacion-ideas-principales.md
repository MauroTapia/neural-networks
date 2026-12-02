# Cap. 4 — Retropropagación: ideas principales

Video: Redes neuronales (Parte 2): Ideas principales de propagación hacia atrás (StatQuest)

## La idea en una frase

**Retropropagación = usar la regla de la cadena para saber cuánta culpa tiene cada perilla en el error, empezando por el final de la red y yendo hacia atrás.**

## Lo que hace el video

Simplifica a propósito: deja **todas las perillas fijas menos una**, el sesgo final (la última suma antes de la salida).

Esa perilla **sube o baja el garabato entero** sin cambiarle la forma. El problema queda así: ¿a qué altura pongo el garabato para que quede lo más cerca posible de los puntos?

## Cómo lo resuelve

1. Arranca con el sesgo en 0.
2. Mide el error: suma de residuales al cuadrado.
3. Calcula la pendiente con la regla de la cadena (dos eslabones):
   - sesgo → predicción: subir el sesgo 1 sube la predicción 1.
   - predicción → error: sale de la fórmula del residual al cuadrado.
   - Se multiplican y da la pendiente.
4. Descenso de gradiente: pasito, recalcular, repetir hasta que la pendiente sea casi 0.

> El script [`02_regla_de_la_cadena.py`](../codigo/02_regla_de_la_cadena.py) hace exactamente esto.

## Por qué "hacia atrás"

```
entrada → capa oculta → salida → ERROR
                              ←  arranca acá
```

- Perilla cerca del final: cadena **corta** hasta el error.
- Perilla del principio: cadena **larga**, atraviesa capas.
- **Truco:** los eslabones del final ya calculados se **reusan** para las perillas de atrás. Ir de atrás para adelante evita repetir cuentas.

## Resumen

1. Cada perilla tiene "culpa" en el error.
2. La regla de la cadena mide esa culpa (la pendiente).
3. Se calcula del final hacia atrás, reusando cuentas.
4. El descenso de gradiente usa esas pendientes para girar todas las perillas.

---

## Pregunta: ¿las neuronas guardan datos adentro?

**No. Adentro solo hay números (pesos y sesgos) y funciones.**

| | ¿Está adentro? |
|---|---|
| Pesos y sesgos | Sí, es lo único que la red guarda. En el ejemplo, **7 números** |
| Funciones de activación | Sí, son la "forma" de cada nodo (softplus, ReLU…) |
| Datos de entrenamiento | **No.** Se usan para entrenar y después se pueden tirar |
| El input que le das | Lo **atraviesa** temporalmente, como agua por un caño |

**¿Dónde está lo aprendido?** En los valores de los pesos. Entrenar es comprimir lo que enseñan los datos en esos números.

- Analogía: una receta tiene las proporciones, no la harina. Las proporciones salieron de probar muchas tortas.
- Con una recta: 1000 puntos → te quedás con 2 números (`m` y `b`) que capturan la tendencia.

**El matiz (AI Safety):** los modelos gigantes, con miles de millones de pesos, **a veces memorizan** pedazos de sus datos, "disueltos" en los pesos. Es un problema real de privacidad y seguridad. Y como el conocimiento está repartido en millones de números y no en filas de una tabla, nadie puede abrir el modelo y leer qué sabe: por eso es una caja negra y existe la **interpretabilidad**.

> El script [`04_que_hay_adentro.py`](../codigo/04_que_hay_adentro.py) muestra que la red entera del cap. 1 son 7 números.

**Bonus del script:** con dosis 0.25 la red predice ~1.87, más que "funciona del todo". Se entrenó con solo 3 puntos, y entre ellos el garabato puede hacer cualquier cosa. Que un modelo se comporte raro con datos que no vio (*generalización*) es otro tema central de AI Safety.

---

## Pregunta: ¿cada tema usa sus propias neuronas?

Idea inicial: "se entrenan 4 neuronas para ciertas preguntas, y cuando llega un input el modelo va solo a esas 4". **No funciona así** (en un modelo normal como ChatGPT).

- **Todas las neuronas se entrenan con todo.** La retropropagación reparte la culpa entre *todas* las perillas en cada paso. Cada peso termina ajustado por ejemplos de todos los temas mezclados.
- **Cada input atraviesa la red entera.** Como la dosis en el ejemplo: no elige por qué nodo ir, pasa por todos.
- **Lo que cambia es qué se "enciende".** Con ReLU, una neurona que recibe algo negativo devuelve 0 y queda apagada. Según la pregunta se prende un **patrón distinto**, pero los patrones se superponen y las neuronas se comparten.

**Analogía: un piano.** Todas las teclas existen siempre y cualquier canción puede usar cualquiera. Lo que distingue una canción es la **combinación** que tocás, y una misma tecla aparece en miles de canciones. Un concepto ("perro", "Python", "triste") no vive en una neurona, sino en una combinación de muchas, y una neurona participa en muchos conceptos.

**Matiz: Mixture of Experts (MoE).** Algunos modelos dividen partes de la red en "expertos" y un *router* decide a cuáles mandar cada palabra, para ahorrar cómputo. Pero los expertos **no se dividen por tema** de forma limpia (la red aprende sola una división que no suele tener sentido para un humano), y muchas partes de la red se usan siempre.

**Por qué importa para AI Safety:** si cada concepto tuviera su neurona, bastaría con buscar "la neurona de mentir". Como están mezclados y superpuestos, la **interpretabilidad** tiene que inventar técnicas para desenredar qué combinaciones representan qué cosa. Gran parte de la investigación actual trata de eso.
