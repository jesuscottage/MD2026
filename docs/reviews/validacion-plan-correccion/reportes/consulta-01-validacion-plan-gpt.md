# Reporte de validación del plan de corrección (Fases 3–5)

## 1. Evaluación del diagnóstico

Su diagnóstico es **razonablemente correcto**, pero probablemente **no explica por sí solo** que el modelo haya quedado por debajo del baseline de clase mayoritaria.

### Sobre la discretización

La discretización de `focos` y `num_cuarto` fue una mala decisión para un Random Forest porque:

* Se perdió información de magnitud.
* Se redujo artificialmente la variabilidad de variables que ya eran naturalmente interpretables.
* Los cortes fueron arbitrarios y no basados en distribución o conocimiento del dominio.
* Random Forest maneja variables numéricas directamente y suele beneficiarse de ello.

Ejemplo:

* Una vivienda con 10 focos y otra con 40 focos terminan en la misma categoría ("alto").
* El modelo pierde capacidad para separar estratos socioeconómicos.

### Sobre el one-hot encoding

También considero que fue una decisión incorrecta para estas variables.

Variables como:

* `mat_pisos`
* `agua_ent`
* `drenaje`

poseen una estructura ordinal evidente.

Al aplicar one-hot:

* Se destruye la relación de orden.
* Se incrementa artificialmente la dimensionalidad.
* Se dificulta que el árbol aproveche umbrales naturales.

Por ejemplo:

```
mat_pisos:
1 = tierra
2 = cemento
3 = mosaico/madera
```

es una escala de calidad claramente creciente.

### Pero hay otras posibles causas

No asumiría que la discretización y el one-hot fueron la única causa.

También revisaría:

#### 1. Selección limitada de variables

Cinco atributos pueden ser insuficientes para separar correctamente cuatro estratos socioeconómicos.

Aunque las correlaciones son razonables, el fenómeno es complejo.

#### 2. Ruido en la variable objetivo

El estrato socioeconómico suele construirse a partir de múltiples dimensiones.

Es posible que existan viviendas con características similares pero clasificadas en estratos distintos.

#### 3. Evaluación basada en accuracy

Si GridSearchCV optimizó accuracy:

```python
scoring='accuracy'
```

el modelo tenderá a favorecer la clase mayoritaria.

#### 4. Posible sobreajuste de RF

Con:

```python
max_depth=None
```

o profundidades altas, podría memorizar patrones de clases pequeñas y generalizar mal.

### Conclusión

El diagnóstico principal es sólido, pero yo estimaría:

* 60–70% del problema: discretización + one-hot.
* 30–40% restante: limitación de atributos, desbalance y optimización inadecuada.

---

## 2. Evaluación del preprocesamiento

En general, el plan es correcto.

### Mantener variables en formato original

Recomiendo:

| Variable   | Tratamiento      |
| ---------- | ---------------- |
| mat_pisos  | ordinal numérica |
| agua_ent   | ordinal numérica |
| drenaje    | ordinal numérica |
| focos      | numérica         |
| num_cuarto | numérica         |

Para Random Forest no se requiere escalado.

### Verificación importante

Antes de modelar revisen:

#### Distribuciones

```python
df.describe()
```

#### Valores imposibles

Por ejemplo:

* focos = 0
* num_cuarto = 0
* códigos fuera del catálogo oficial

#### Outliers extremos

No porque RF sea sensible (no lo es demasiado), sino para validar calidad de datos.

### Paso que sí agregaría

#### Análisis de monotonicidad

Revisar si efectivamente existe relación ordenada:

```python
df.groupby("est_socio")["focos"].mean()
```

y análogos para todas las variables.

Si los promedios evolucionan de forma monotónica entre estratos, es una buena señal.

### Boxplots

Excelente decisión.

Los boxplots por estrato permiten validar capacidad discriminante.

---

## 3. Evaluación de la métrica

### Sí: Macro F1 es mucho mejor que Accuracy

Con distribución:

| Clase      | %     |
| ---------- | ----- |
| Bajo       | 9.8%  |
| Medio bajo | 56.7% |
| Medio alto | 19.8% |
| Alto       | 13.8% |

Accuracy es engañosa.

Un clasificador trivial logra:

```
56.7%
```

sin aprender nada.

### Recomiendo

Usar:

```python
scoring='f1_macro'
```

en GridSearchCV.

Es una decisión metodológicamente correcta.

### Métricas a reportar

#### Principal

* Macro F1

#### Secundarias

* Accuracy
* Recall macro
* Precision macro
* Weighted F1

### Métrica adicional muy útil

Sugiero incluir:

```python
balanced_accuracy_score
```

La balanced accuracy es muy apreciada en problemas desbalanceados.

Incluso podría reportarse junto a Macro F1 como métricas principales.

---

## 4. Evaluación de hiperparámetros

El grid es razonable, pero puede mejorarse.

### Lo que está bien

```python
n_estimators
max_depth
min_samples_split
min_samples_leaf
class_weight
```

son los hiperparámetros más relevantes.

### Lo que agregaría

#### max_features

Muy importante en Random Forest.

```python
'max_features': ['sqrt', 'log2', None]
```

Con solo 5 atributos puede influir bastante.

#### Criterion

```python
'criterion': ['gini', 'entropy']
```

A veces produce diferencias apreciables.

### Lo que quitaría

No veo necesario:

```python
n_estimators=500
```

si el tiempo de ejecución preocupa.

Con 3,754 registros:

```python
100, 200, 300
```

es suficiente.

### Tamaño del grid

Su grid actual es totalmente manejable para Colab.

---

## 5. Evaluación de Gradient Boosting como plan B

Estoy de acuerdo con probarlo.

Pero no como último recurso.

### Mi recomendación

Comparar desde el inicio:

1. Random Forest
2. Gradient Boosting

y reportar ambos.

En minería de datos académica esto fortalece la sección de evaluación.

### ¿Por qué puede funcionar mejor?

Gradient Boosting suele:

* Capturar relaciones más sutiles.
* Aprovechar mejor pocos atributos.
* Generar fronteras más refinadas.

### Precaución

No maneja directamente el desbalance tan cómodamente como Random Forest.

Por ello evaluaría:

* Macro F1
* Recall de clases minoritarias

antes de decidir.

### Alternativa adicional

También probaría:

```python
ExtraTreesClassifier
```

Está en scikit-learn.

Es muy fácil de justificar académicamente.

---

## 6. Expectativa realista de rendimiento

Aquí considero que su expectativa es demasiado optimista.

### Accuracy ≥ 60%

Sí es realista.

De hecho lo esperaría.

### Accuracy 65–70%

Posible, pero no garantizado.

Depende de cuánto poder predictivo tengan realmente esos cinco atributos.

### Accuracy >70%

No lo consideraría objetivo principal.

Con:

* solo 5 variables,
* 4 clases,
* clases desbalanceadas,
* correlaciones máximas alrededor de 0.5,

70% empieza a ser exigente.

### Mi estimación

Tras corregir el pipeline:

| Métrica           | Rango esperado |
| ----------------- | -------------- |
| Accuracy          | 60–68%         |
| Macro F1          | 0.50–0.65      |
| Weighted F1       | 0.60–0.70      |
| Balanced Accuracy | 0.50–0.65      |

### Sobre Macro F1 ≥ 0.65

Es posible.

Pero yo lo pondría como objetivo aspiracional.

Un objetivo más realista sería:

```
Macro F1 ≥ 0.55
```

---

## 7. Puntos ciegos y riesgos

### 1. No existe benchmark lineal

Antes de Random Forest deberían construir:

```python
DummyClassifier
```

y también:

```python
DecisionTreeClassifier
```

Esto ayuda a justificar el valor agregado del modelo final.

---

### 2. No se analiza importancia de variables antes del modelado

Recomiendo:

* Mutual Information
* ANOVA/Kruskal-Wallis
* Importancia RF

para validar que las 5 variables realmente aportan.

---

### 3. Falta validación cruzada en resultados finales

No basta con:

```python
train_test_split
```

Idealmente reportar:

```python
cross_val_score
```

o resultados promedio de CV.

---

### 4. ROC multiclase puede no ser la mejor visualización

Para cuatro clases desbalanceadas:

* Matriz de confusión
* Precision-Recall
* F1 por clase

aportan más información.

ROC multiclase puede incluirse, pero no la haría protagonista.

---

### 5. Riesgo de correlaciones moderadas

Existe correlación entre:

* focos ↔ num_cuarto = 0.553
* agua_ent ↔ drenaje = 0.596

No es problemática para RF.

Pero sí indica que quizá los cinco atributos contienen menos información independiente de la que aparentan.

---

## 8. Recomendaciones concretas

| Prioridad | Acción                                            | Justificación                                 |
| --------- | ------------------------------------------------- | --------------------------------------------- |
| Alta      | Eliminar discretización de `focos` y `num_cuarto` | Recupera información predictiva perdida       |
| Alta      | Mantener ordinales como numéricas                 | Conserva orden natural de calidad de vivienda |
| Alta      | Optimizar con Macro F1                            | Evita sesgo hacia la clase mayoritaria        |
| Alta      | Incluir DummyClassifier                           | Benchmark metodológico obligatorio            |
| Alta      | Reportar matriz de confusión                      | Permite evaluar desempeño por clase           |
| Media     | Agregar `max_features` al GridSearch              | Hiperparámetro importante en RF               |
| Media     | Probar `criterion=['gini','entropy']`             | Puede mejorar separación                      |
| Media     | Comparar RF vs Gradient Boosting                  | Fortalece análisis experimental               |
| Media     | Reportar Balanced Accuracy                        | Muy útil con clases desbalanceadas            |
| Baja      | Probar ExtraTreesClassifier                       | Modelo adicional sencillo y competitivo       |
| Baja      | Incluir curvas Precision-Recall                   | Más informativas que ROC en este contexto     |

---

## 9. Veredicto final

El plan de corrección está bien fundamentado y corrige dos errores metodológicos importantes: la discretización innecesaria de variables numéricas y la aplicación de one-hot encoding a variables ordinales. Ambas decisiones probablemente redujeron significativamente la capacidad predictiva del modelo original y justifican repetir completamente las fases de transformación y modelado.

Sin embargo, no asumiría que esas correcciones por sí solas llevarán el desempeño a niveles cercanos al 70% de accuracy. Con únicamente cinco atributos y una variable objetivo de cuatro clases desbalanceadas, una expectativa más realista sería obtener entre 60% y 68% de accuracy y un Macro F1 entre 0.55 y 0.65. Mi recomendación es mantener Random Forest como modelo principal, optimizar con Macro F1 y Balanced Accuracy, incorporar benchmarks (DummyClassifier y árbol simple), y comparar desde el inicio contra Gradient Boosting. Si después de estas correcciones el modelo sigue apenas por encima del baseline, la explicación más probable será la limitación informativa impuesta por la restricción de solo cinco atributos, más que un problema de modelado.
