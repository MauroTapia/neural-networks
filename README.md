# neural-networks

**Redes neuronales — de cero a AI Safety**

Mi registro de aprendizaje de redes neuronales. El objetivo es llegar a un nivel que me permita entender y aportar en **AI Safety** (en especial interpretabilidad).

Acá voy subiendo notas de cada capítulo/video que veo, explicaciones con mis palabras y código para experimentar.

## El ciclo de entrenamiento

![Cómo aprende una red neuronal: el ciclo de entrenamiento](diagramas/ciclo-entrenamiento.svg)

## Estructura

```
notas/     Apuntes por capítulo, en lenguaje simple
codigo/    Experimentos en Python para ver las ideas funcionando
diagramas/  Diagramas (hechos con Archify; la fuente JSON está en diagramas/fuentes)
recursos.md  Videos, cursos y lecturas
```

## Progreso

| # | Tema | Notas | Código |
|---|------|-------|--------|
| 1 | Dentro de la caja negra | [notas](notas/01-dentro-de-la-caja-negra.md) | [red con softplus](codigo/01_red_softplus.py) |
| 2 | Regla de la cadena y residuales | [notas](notas/02-regla-de-la-cadena.md) | [regla de la cadena](codigo/02_regla_de_la_cadena.py) |
| 3 | Descenso de gradiente | [notas](notas/03-descenso-de-gradiente.md) | [descenso de gradiente](codigo/03_descenso_de_gradiente.py) |
| 4 | Retropropagación: ideas principales | [notas](notas/04-retropropagacion-ideas-principales.md) | [qué hay adentro](codigo/04_que_hay_adentro.py) |

## Ruta planeada

1. Serie de redes neuronales (intuición primero, sin trabarme en las fórmulas)
2. **micrograd** de Andrej Karpathy: construir una red desde cero en Python
3. 3Blue1Brown: *Essence of Calculus* y *Essence of Linear Algebra*
4. PyTorch y redes más grandes
5. Interpretabilidad y AI Safety

## Cómo correr el código

```bash
pip install numpy matplotlib
python codigo/01_red_softplus.py
```
