# Cap. 1 — Dentro de la caja negra

## La idea en una frase

Una red neuronal es una máquina que aprende a dibujar una línea (un "garabato") que pase por los datos.

## Las piezas

- **Nodos:** las "estaciones" donde se aplica una función de activación.
- **Conexiones:** los caminos entre nodos. Cada una tiene un **peso** que multiplica.
- **Sesgos:** números que se suman en cada nodo.
- **Capas ocultas:** las capas de nodos entre el input y el output.
- **La red:** todo eso junto, funcionando como una sola gran función: entra un input, sale una predicción.

## Funciones de activación

Son la "curva doblada" que aplica cada nodo oculto. Ejemplos:

- **Softplus:** `log(1 + e^x)` — una rampa suave
- **ReLU:** `max(0, x)` — una rampa con esquina
- **Sigmoid:** `1 / (1 + e^-x)` — una "S"

## Ejemplo del video (dosis de un remedio)

Los datos: el remedio no funciona con dosis baja ni alta, solo con dosis media. Ninguna recta puede dibujar eso.

Con dosis = 0, en el nodo de arriba:

```
0 × (-34.4) + 2.14 = 2.14
softplus(2.14) = log(1 + e^2.14) ≈ 2.25
```

Probando todas las dosis de 0 a 1 se obtiene una curva por nodo. Cada curva se multiplica por un peso de salida, se suman, se agrega un sesgo final, y sale la "montañita" que encaja con los datos.

## Pesos y sesgos = perillas

- Los pesos y sesgos son las **perillas** de la máquina.
- **Entrenar** es girar las perillas hasta que la red responda bien a los ejemplos conocidos.
- Una vez entrenada, las perillas **quedan fijas**. Lo único que cambia es el input.
- Analogía: en `y = m·x + b`, una vez ajustada la recta, `m` y `b` no cambian; solo cambia `x`.

## Garabatos = piezas de Lego

Cada nodo oculto aporta una pieza (una curva simple estirada, dada vuelta o corrida). La salida suma las piezas.

- Pocos nodos → formas simples
- Más nodos y capas → formas tan complejas como haga falta

## Conexión con AI Safety

Un modelo de lenguaje es esta misma idea con miles de millones de perillas. Sabemos que funciona, pero no qué representa cada pedacito: eso es la "caja negra". La **interpretabilidad** intenta abrirla y entender qué aprendió el modelo.
