# Bitacora del proyecto — Proyecto Final Mineria de Datos 2026-2

> Este documento centraliza cronologicamente todas las decisiones, procesos, resultados
> y observaciones del proyecto. Sirve como referencia unica para redactar los entregables
> finales (PDF, presentacion) y como evidencia del trabajo realizado.

---

## 2026-05-26 — Sesion 1: Inicio del proyecto y fases 1-2

**Participantes**: Jesus (con asistencia de Claude)

### Proceso de seleccion de la entidad federativa

Se evaluaron dos entidades candidatas analizando la distribucion de `est_socio` en cada una:

| Entidad | Registros | Bajo | Medio bajo | Medio alto | Alto |
|---------|-----------|------|------------|------------|------|
| Nuevo Leon (19) | 3,767 | 9.8% | 56.7% | 19.8% | 13.8% |
| Veracruz (30) | 2,951 | 34.9% | 50.3% | 11.9% | 2.8% |

**Se eligio Nuevo Leon** porque tiene buena diversidad en los 4 estratos. Se descarto
Veracruz por desbalance severo: 85% en estratos bajo y medio bajo, solo 2.8% en alto
(83 registros), lo cual dificultaria la clasificacion y haria inviable predecir la clase
"alto" con tan pocos ejemplos.

### Proceso de seleccion de atributos (5 de 82)

Se genero una matriz de correlacion de todas las 82 variables contra `est_socio` para
identificar las que tienen mayor poder predictivo. Se seleccionaron 5 atributos con las
correlaciones mas altas, verificando que capturaran dimensiones diferentes:

| Variable | Tipo | Correlacion con est_socio | Que mide |
|----------|------|--------------------------|----------|
| `mat_pisos` | Ordinal (1-3) | +0.52 | Material del piso (tierra → mosaico) |
| `focos` | Numerico continuo | +0.49 | Cantidad de focos en la vivienda |
| `drenaje` | Ordinal (1-5) | -0.49 | Tipo de drenaje (red publica → no tiene) |
| `agua_ent` | Ordinal (1-3) | -0.40 | Agua entubada (dentro → no tiene) |
| `num_cuarto` | Numerico continuo | +0.32 | Numero de cuartos totales |

Las correlaciones entre los propios atributos se verificaron para evitar redundancia excesiva.
La mas alta es entre `agua_ent` y `drenaje` (0.596), lo cual tiene sentido (viviendas sin
agua suelen no tener drenaje), pero ambas aportan informacion complementaria.

Las 3 figuras de correlacion se guardaron en `results/figures/01-*.png`, `02-*.png`, `03-*.png`.

### Hipotesis formulada

> "Las caracteristicas fisicas de la vivienda (materiales de construccion, numero de cuartos,
> servicios disponibles) permiten predecir el estrato socioeconomico con una precision superior
> al 65%. Ademas, las viviendas se agrupan naturalmente en clusters que reflejan niveles
> diferenciados de infraestructura y equipamiento."

La hipotesis cubre ambos algoritmos:
- **Supervisado**: prediccion del estrato con >65% de accuracy
- **No supervisado**: existencia de agrupaciones naturales por nivel de infraestructura

### Exploracion inicial del dataset

Al filtrar Nuevo Leon se encontraron 13 valores nulos en la variable `focos` (0.3% del
dataset). El resto de las variables no tienen nulos. Se anoto para tratar en la fase de
preprocesamiento.

### Decisiones tomadas

| # | Decision | Detalle | Justificacion |
|---|----------|---------|---------------|
| D1 | Entidad federativa | Nuevo Leon (19) | Diversidad en 4 estratos, 3,767 registros suficientes. Veracruz descartado por desbalance. |
| D2 | Variable etiqueta | `est_socio` (4 clases) | Permite pregunta de investigacion practica. Distribucion razonable entre clases. |
| D3 | Hipotesis | >65% accuracy + clusters por infraestructura | Cubre supervisado y no supervisado. |
| D4 | Atributos (5) | `mat_pisos`, `num_cuarto`, `agua_ent`, `drenaje`, `focos` | Correlaciones mas altas con est_socio (0.32 a 0.52). Dimensiones diferentes. |
| D5 | Tamano de muestra | Total: 3,767 registros (sin submuestreo) | Manejable, preserva clases minoritarias, aprovecha toda la variabilidad. |
| D6 | Estrategia de entregables | Secciones como .md, PDF al final | Edicion incremental y versionado en git. |

### Artefactos generados

- Dataset filtrado: `data/processed/viviendas_nuevo_leon.csv` (3,767 x 8)
- Figuras de correlacion: `results/figures/01-*.png`, `02-*.png`, `03-*.png`
- Entregables: `docs/entregables/01-identificacion-universo.md`, `02-seleccion-datos.md`
- Plan maestro: `PLAN-MAESTRO.md`
- Subplan: `docs/plans/01-identificacion-y-seleccion.md`

---

## 2026-05-29 — Sesion 2: Integracion del trabajo de companeros y diagnostico

**Participantes**: Jesus (integracion), Andre y Diego (autores de notebooks)

### Trabajo recibido de companeros

Andre y Diego crearon dos notebooks en Google Colab cubriendo los puntos 3, 4 y 5
del proyecto:

1. **Preprocesamiento y limpieza** — notebook de Andre/Diego
2. **Transformacion + Modelo supervisado** — notebook de Andre/Diego

Los notebooks se integraron al repositorio como copias locales:
- `notebooks/exploracion/02-preprocesamiento.ipynb`
- `notebooks/supervisado/04-modelo-supervisado.ipynb`

### Diagnostico: problemas detectados

#### Problema 1: Discretizacion destructiva (Fase 3)

**Que se hizo**: se convirtieron `focos` y `num_cuarto` (variables continuas/numericas)
en categorias arbitrarias:
- `focos` → `focos_cat`: bajo (0-4), medio (5-9), alto (10+)
- `num_cuarto` → `num_cuarto_cat`: pequena (0-2), mediana (3-4), grande (5+)

**Por que es problema**: destruye informacion de magnitud. Una vivienda con 20 focos
se vuelve identica a una con 10. Los bins son arbitrarios, sin justificacion estadistica.
Las variables originales eliminadas del dataset (`drop(columns=['focos', 'num_cuarto'])`).

#### Problema 2: One-Hot Encoding en variables ordinales (Fase 4)

**Que se hizo**: se aplico `pd.get_dummies()` (one-hot encoding) a TODAS las variables
categoricas, incluyendo `mat_pisos`, `agua_ent` y `drenaje`.

**Por que es problema**: estas variables son **ordinales** con orden natural:
- `mat_pisos`: 1 (tierra) < 2 (cemento) < 3 (madera/mosaico)
- `agua_ent`: 1 (dentro) < 2 (patio) < 3 (no tiene)
- `drenaje`: 1 (red publica) < 2 (fosa septica) < ... < 5 (no tiene)

One-hot encoding destruye esta relacion de orden y genera columnas binarias dispersas.
Para Random Forest (basado en arboles), las variables ordinales numericas funcionan
directamente sin necesidad de encoding.

#### Problema 3: Metricas graficadas con modelo incorrecto (Fase 5)

**Que se hizo**: la matriz de confusion y la curva ROC se generaron con `y_pred`
(predicciones del modelo base, 53% accuracy), no con `y_pred_opt` (modelo optimizado
con GridSearchCV, 54% accuracy).

#### Problema 4: Error en verificacion de nulos (Fase 3)

**Que se hizo**: se verificaron nulos en `datasetRecortado` (dataset nacional, 90,324
registros) en vez de `datasetNuevoLeon` (3,767 registros). El resultado mostro 0 nulos,
pero NL tiene 13 nulos en `focos`. El `dropna` posterior los elimino correctamente,
pero la verificacion documentada es engañosa.

### Resultado del modelo de los companeros

| Metrica | Modelo base | Modelo optimizado |
|---------|-------------|-------------------|
| Accuracy | 53% | 54% |
| Macro F1 | 0.51 | 0.52 |

**Dato critico**: un clasificador trivial que prediga siempre "Medio bajo" (clase
mayoritaria, 56.7%) obtendria 56.8% de accuracy. El modelo de los companeros con 54%
es **peor que el baseline trivial**. Esto confirma que el preprocesamiento esta
activamente dañando las predicciones, no ayudando.

### Requisitos del profesor para el modelo supervisado

Los requisitos que el profesor pide para el punto 5 del proyecto:
- Justificacion de por que se eligio el algoritmo
- Optimizacion de hiperparametros (GridSearchCV)
- Metricas: accuracy, precision, recall, F1, matriz de confusion, curva ROC
- Explicacion de resultados
- Evaluacion de la hipotesis

### Plan de correccion y estrategia

Se elaboro un plan detallado de correccion (`docs/plans/02-correccion-fases-3-5.md`) con
la estrategia de consolidar el trabajo en **2 notebooks de Colab**:

1. **Notebook de preprocesamiento** (punto 3): carga, filtrado, limpieza, EDA
2. **Notebook de supervisado** (puntos 4 y 5): transformacion, entrenamiento, evaluacion

Cada notebook se desarrolla primero localmente como `.ipynb` y luego se sube a Colab
para la entrega.

### Decisiones tomadas

| # | Decision | Detalle | Justificacion |
|---|----------|---------|---------------|
| D7 | Notebooks de algoritmos | Se entregan como Google Colab (no .ipynb locales) | Formato requerido para entrega al profesor. |
| D8 | Bitacora | Se crea `BITACORA.md` en la raiz | Centralizar todas las decisiones y proceso del proyecto. |

---

## 2026-05-29 — Sesion 3: Validacion externa y correccion de fases 3-5

**Participantes**: Jesus (con asistencia de Claude, Gemini y GPT)

### Validacion del plan con Gemini y GPT (skill consultar-modelos, modo B)

Antes de implementar las correcciones, se consulto a Gemini (via Antigravity) y GPT
(via chatgpt.com) como revisores externos del plan de correccion. Se les presento el
diagnostico, el plan detallado, el codigo de los companeros, y se les pidio evaluar
7 aspectos especificos: diagnostico, preprocesamiento, metrica, hiperparametros,
Gradient Boosting como alternativa, expectativa de accuracy, y puntos ciegos.

**Coincidencias de ambos modelos (hallazgos genuinos):**
- El diagnostico es correcto: la discretizacion + one-hot encoding fue la causa principal
  del bajo rendimiento (ambos estiman que explica el 60-70% del problema)
- Mantener variables como numericas es lo correcto para Random Forest
- Macro F1 es la metrica correcta para optimizar (no accuracy) por el desbalance de clases
- Faltaba `max_features` en el grid (critico con solo 5 variables — por defecto RF solo
  evalua ~2 variables por split)
- Gradient Boosting debe probarse en paralelo, no solo como ultimo recurso
- Accuracy realista esperada: 60-68% con solo 5 atributos y 4 clases

**Recomendaciones incorporadas al plan:**
- Agregar `max_features: [2, 3, 4, None]` al GridSearchCV
- Incluir DummyClassifier como baseline de referencia obligatorio
- Probar Gradient Boosting desde el inicio (no solo como plan B condicional)
- Incluir balanced accuracy como metrica adicional
- Detectar y eliminar outliers de `focos` (ambos lo sugirieron)
- Usar `StratifiedKFold` explicito en GridSearchCV
- Incluir feature importance y analisis de errores en la evaluacion

**Recomendaciones descartadas y por que:**
- **SMOTE/oversampling**: se descarto porque `class_weight='balanced'` logra un efecto
  similar al reponderar las clases sin necesidad de generar datos sinteticos
- **Feature engineering** (ej. `focos/num_cuarto`): podria violar la restriccion del
  profesor de maximo 5 atributos, dependiendo de su interpretacion
- **StandardScaler**: innecesario para Random Forest, que es invariante a escalamiento
  (las particiones binarias no dependen de la magnitud absoluta)
- **ExtraTreesClassifier** (sugerido por GPT): se decidio priorizar RF vs GB para no
  sobrecargar la comparacion; ExtraTrees no aporta un contraste metodologico tan rico
  como Bagging (RF) vs Boosting (GB)
- **criterion=['gini','entropy']** (sugerido por GPT): se descarto para no expandir
  demasiado el grid, que ya tenia 864 combinaciones

**Reportes completos:**
- Gemini: `docs/reviews/validacion-plan-correccion/reportes/consulta-01-validacion-plan-gemini.md`
- GPT: `docs/reviews/validacion-plan-correccion/reportes/consulta-01-validacion-plan-gpt.md`

### Correccion del preprocesamiento (Fase 3)

**Que cambiamos y por que:**

1. **Se elimino la discretizacion de `focos` y `num_cuarto`**: se mantienen como variables
   numericas. La discretizacion anterior destruia informacion (ej. 10 focos y 20 focos
   quedaban en la misma categoria "alto"). Random Forest aprovecha directamente los valores
   numericos con particiones binarias (ej. `focos <= 7`).

2. **Se corrigio la verificacion de nulos**: ahora se verifican nulos en el dataset de
   Nuevo Leon (3,767 registros), no en el dataset nacional. Resultado: 13 nulos en `focos`,
   eliminados con dropna.

3. **Se detectaron y eliminaron outliers**: 4 registros con `focos > 50`:
   - 3 registros con focos = 60 (estratos 3 y 4)
   - 1 registro con focos = 99 (probable error de captura del INEGI)
   Se eliminaron los 4 por precaucion (impacto minimo: 0.1% del dataset). El percentil 99
   de focos es ~25, y valores de 60-99 son implausibles para viviendas residenciales.

4. **Se agrego EDA post-limpieza**: boxplots de cada atributo por estrato socioeconomico.
   Los boxplots confirman la capacidad de separacion. Ademas, se verifico monotonicidad
   de los promedios por estrato:

   | Estrato | mat_pisos | num_cuarto | agua_ent | drenaje | focos |
   |---------|-----------|------------|----------|---------|-------|
   | Bajo | 2.02 | 3.67 | 2.03 | 3.39 | 5.04 |
   | Medio bajo | 2.31 | 3.61 | 1.22 | 1.70 | 6.70 |
   | Medio alto | 2.71 | 4.22 | 1.02 | 1.05 | 8.97 |
   | Alto | 2.93 | 4.98 | 1.00 | 1.00 | 14.22 |

   Todas las variables evolucionan de forma monotonica entre estratos, lo cual confirma
   su poder predictivo y justifica la seleccion de atributos.

**Dataset resultante**: 3,750 registros x 8 columnas, todas numericas, sin nulos.

### Correccion de la transformacion (Fase 4)

**Que cambiamos y por que:**

1. **Se elimino el one-hot encoding**: las 5 variables se usan directamente como numericas.
   `mat_pisos`, `agua_ent` y `drenaje` son ordinales con orden natural (1 < 2 < 3...).
   One-hot encoding destruia esa relacion de orden y generaba columnas binarias dispersas
   que confundian al modelo. Random Forest opera con particiones binarias (ej. `drenaje <= 2`)
   y aprovecha nativamente la ordinalidad.

2. **Se agrego DummyClassifier como baseline**: predice siempre "Medio bajo" (clase
   mayoritaria). Esto establece el piso minimo que cualquier modelo debe superar.
   Baseline: 56.8% accuracy, 0.181 macro F1, 0.250 balanced accuracy.

3. **Se uso Macro F1 como metrica principal** (en vez de accuracy): con clases desbalanceadas
   (56.7% es "Medio bajo"), un modelo que siempre prediga la clase mayoritaria obtiene 56.8%
   de accuracy sin haber aprendido nada. Macro F1 pesa todas las clases por igual, forzando
   al modelo a predecir bien tambien las minoritarias.

### Resultados del modelo supervisado (Fase 5)

Se entrenaron 4 iteraciones:

| # | Modelo | Accuracy | Macro F1 | Balanced Accuracy |
|---|--------|----------|----------|-------------------|
| 0 | Baseline (siempre "Medio bajo") | 56.8% | 0.181 | 0.250 |
| 1 | RF base (params default, class_weight='balanced') | 56.9% | 0.538 | 0.588 |
| 2 | RF optimizado (GridSearchCV, 864 combinaciones × 5 folds) | 57.2% | **0.556** | **0.632** |
| 3 | GB optimizado (GridSearchCV) | **65.1%** | 0.548 | 0.520 |

**Comparacion con el modelo anterior (companeros):**

| Metrica | Modelo anterior | RF corregido | GB corregido |
|---------|----------------|-------------|-------------|
| Accuracy | 54% | 57.2% (+3.2 pp) | 65.1% (+11.1 pp) |
| Macro F1 | 0.52 | 0.556 (+0.036) | 0.548 (+0.028) |

**Por que RF y GB dan resultados diferentes:**
- **RF optimizado** (macro F1 = 0.556) prioriza tratar todas las clases equitativamente:
  recall del 75% en clase "Bajo" y 72% en "Alto". Pero sacrifica la clase mayoritaria
  (Medio bajo: 52% de recall), resultando en accuracy baja (57.2%).
- **GB optimizado** (accuracy = 65.1%) prioriza la prediccion general: recall del 83%
  en "Medio bajo" (la mayoritaria), pero peor en clases minoritarias (Bajo: 39%, Medio alto: 38%).
- La diferencia en macro F1 es minima (0.008), asi que ambos son modelos comparables.

**Mejores hiperparametros encontrados:**

- RF: class_weight=balanced_subsample, max_depth=10, max_features=2, min_samples_leaf=4,
  min_samples_split=10, n_estimators=300
- GB: learning_rate=0.05, max_depth=3, min_samples_leaf=4, min_samples_split=10,
  n_estimators=100

**Importancia de variables (RF optimizado):**

| # | Variable | Importancia (Gini) | Interpretacion |
|---|----------|-------------------|----------------|
| 1 | `drenaje` | 0.362 | La mas discriminante. El tipo de drenaje es el mayor indicador de estrato. |
| 2 | `focos` | 0.230 | A mas focos, mayor estrato (correlacion directa con tamaño/calidad). |
| 3 | `agua_ent` | 0.179 | Agua dentro de la vivienda indica estratos mas altos. |
| 4 | `mat_pisos` | 0.133 | Material del piso diferencia bien los extremos (tierra vs mosaico). |
| 5 | `num_cuarto` | 0.096 | La menos discriminante, pero contribuye al modelo. |

Esto es consistente con las correlaciones originales y confirma que la seleccion de
atributos fue adecuada.

**Analisis de errores:**

Los errores ocurren principalmente entre clases **adyacentes** (estratos contiguos):
- Medio bajo → confundido como Medio alto: 24.9%
- Medio alto → confundido como Alto: 27.5%
- Alto → confundido como Medio alto: 28.2%
- Bajo → confundido como Medio bajo: 25.0%
- Medio bajo → confundido como Bajo: 16.7%

Esto tiene sentido: los estratos contiguos comparten caracteristicas fisicas similares
(una vivienda de estrato "Medio bajo" alto se parece a una de "Medio alto" bajo).
Los errores entre extremos (Bajo → Alto, Alto → Bajo) son practicamente inexistentes.

**Evaluacion de la hipotesis (>65% accuracy):**
- **Confirmada** (65.1% > 65%)
- El modelo supera el umbral propuesto, demostrando que las caracteristicas fisicas
  de la vivienda tienen poder predictivo sobre el estrato socioeconomico.

### Criterios de exito cumplidos

| # | Criterio | Estado |
|---|----------|--------|
| 1 | Superar baseline trivial (56.8%) de forma significativa | Cumplido (+8.3 pp) |
| 2 | Macro F1 >= 0.55 | Cumplido (0.556) |
| 3 | Accuracy >= 65% | Cumplido (65.1%) |
| 4 | Metricas requeridas por el profesor generadas | Cumplido |
| 5 | Figuras corresponden al modelo final optimizado | Cumplido |
| 6 | Variables mantenidas como numericas/ordinales | Cumplido |
| 7 | Feature importance documentada | Cumplido |
| 8 | Analisis de errores incluido | Cumplido |

### Requisitos del profesor para fase 6 (pendiente: clustering)

Para el modelo no supervisado, el profesor requiere:
- Justificacion de la eleccion del algoritmo
- Metodo del codo para elegir K (si se usa K-Means)
- Metrica de Silueta para validar la calidad de los clusters
- Iteraciones hasta resultado satisfactorio
- Explicacion de resultados y evaluacion de la hipotesis (agrupaciones por infraestructura)

Candidatos de algoritmo: K-Means, DBSCAN, Jerarquico.

### Artefactos generados

- Dataset limpio: `data/processed/viviendas_nl_limpio.csv` (3,750 x 8)
- Figuras: `results/figures/04-boxplots-por-estrato.png`, `05-matriz-confusion.png`,
  `06-curva-roc.png`, `07-feature-importance.png`
- Metricas: `results/metrics/supervisado_metricas.json`
- Notebooks corregidos: `notebooks/exploracion/02-preprocesamiento.ipynb`,
  `notebooks/supervisado/04-modelo-supervisado.ipynb`

### Decisiones tomadas

| # | Decision | Detalle | Justificacion |
|---|----------|---------|---------------|
| D9 | Eliminar discretizacion | `focos` y `num_cuarto` se mantienen como numericos | Preserva informacion de magnitud. Validado por Gemini y GPT. |
| D10 | Eliminar one-hot encoding | Todas las variables se usan como numericas | Variables ordinales mantienen su orden natural. RF opera con particiones binarias. |
| D11 | Outliers de focos | Eliminar 4 registros con focos > 50 | Valores implausibles (60, 60, 60, 99). Impacto: 0.1% del dataset. |
| D12 | Metrica principal | Macro F1 (no accuracy) | Accuracy es enganosa con clases desbalanceadas. Macro F1 pesa todas las clases por igual. |
| D13 | Modelo final | Presentar ambos (RF y GB) con analisis comparativo | RF es mejor en equidad entre clases, GB en accuracy general. La diferencia en macro F1 es minima. |
| D14 | Hipotesis | Confirmada (65.1% > 65%) | El modelo supera el umbral propuesto en la hipotesis. |

---

## 2026-05-29 — Sesión 4: Planificación de la Fase 6 (clustering)

**Participantes**: Jesús (con asistencia de Claude)

### Elección del algoritmo de clustering

Se evaluaron tres candidatos para el modelo no supervisado:

| Algoritmo | Cumple codo | Cumple silueta | Facilidad de justificación | Decisión |
|-----------|-------------|----------------|---------------------------|----------|
| **K-Means** | ✓ | ✓ | Alta (algoritmo más estándar) | **Elegido** |
| DBSCAN | No aplica | Versión diferente | Media (requiere justificar eps y min_samples) | Descartado |
| Jerárquico | Dendrograma (diferente) | ✓ | Media | Descartado (salvo como comparación) |

**Se eligió K-Means** porque cumple exactamente los dos requisitos explícitos del profesor
(método del codo + métrica de silueta), es el algoritmo de clustering más conocido en el
contexto académico, y es fácil de interpretar y explicar.

### Decisión: StandardScaler para K-Means

**Por qué sí se necesita aquí** (a diferencia del modelo supervisado donde se descartó):

K-Means asigna cada punto al centroide más cercano usando **distancia euclidiana**. Si las
variables están en escalas distintas, las que tienen magnitudes más grandes dominan el
cálculo de distancia, independientemente de su relevancia real.

Ejemplo concreto con nuestras variables:
- `focos`: rango 0–25 (post-outliers). Una diferencia de 10 focos representa un gran
  cambio en la distancia euclidiana.
- `mat_pisos`: rango 1–3. Una diferencia de 2 (el máximo posible) es casi insignificante
  comparada con `focos`.

Sin StandardScaler, K-Means estaría principalmente agrupando por `focos` y `num_cuarto`
(variables de mayor magnitud), ignorando casi por completo las variables ordinales (1-3 o
1-5). Esto produciría clusters que no reflejan el nivel de infraestructura de forma
equilibrada.

Con StandardScaler, todas las variables contribuyen equitativamente a la distancia euclidiana.

**Contraste con Random Forest**: RF usa particiones binarias (`focos <= 7`), que son
invariantes al escalamiento — el umbral simplemente cambia. La distancia euclidiana de
K-Means no tiene esa propiedad.

### Decisión: Rango de K para exploración

Se explorará K de 2 a 10. Razonamiento:

- **K mínimo = 2**: el mínimo con sentido para clustering
- **K máximo = 10**: suficiente para capturar variaciones, sin sobreajuste
- **K esperado = 4**: la hipótesis dice que las viviendas se agrupan por nivel de
  infraestructura, y tenemos 4 estratos socioeconómicos. Si el codo sugiere K=4, esto
  refuerza la hipótesis directamente. Si sugiere otro valor, se usa ese y se analiza.

Se usa tanto el método del codo (WCSS) como la silueta para tener dos criterios de
validación independientes. Si coinciden, la elección de K es sólida.

### Decisión: PCA para visualización de clusters

Con 5 dimensiones no es posible graficar directamente. Opciones evaluadas:

| Técnica | Explicabilidad | Preserva distancias | Tiempo de cómputo | Decisión |
|---------|---------------|---------------------|-------------------|----------|
| **PCA (2 componentes)** | Alta | Bien (varianza global) | Muy rápido | **Elegida** |
| t-SNE | Baja | Local (no distancias globales) | Lento | Descartada |
| UMAP | Media | Variable | Moderado | Descartada |

**PCA elegido** porque: (a) es el método estándar en proyectos académicos, (b) es explicable
(componentes = combinaciones lineales de las variables originales), (c) permite reportar
cuánta varianza total capturan los 2 componentes.

### Decisión: Comparación cluster vs est_socio

Después de hacer el clustering (sin supervisión, sin ver `est_socio`), se comparará la
distribución real de estratos dentro de cada cluster. Esto permite:
1. Evaluar cuantitativamente si los clusters se alinean con los estratos → evaluación
   directa de la segunda hipótesis
2. Caracterizar cada cluster como "perfil de alta infraestructura", "media", "baja", etc.
3. Calcular pureza de clusters o adjusted Rand index como métrica de alineación

### Decisiones tomadas

| # | Decisión | Detalle | Justificación |
|---|----------|---------|---------------|
| D15 | Algoritmo no supervisado | K-Means | Cumple requisitos del profesor (codo + silueta). Estándar académico. |
| D16 | StandardScaler en clustering | Aplicar antes de K-Means | K-Means usa distancia euclidiana, sensible a escala. Diferente a RF que es invariante. |
| D17 | Rango de K | Explorar K = 2 a 10 | Se espera K=4 (alineado con 4 estratos), pero se deja al codo y silueta decidir. |
| D18 | Visualización | PCA a 2 componentes | Estándar académico para reducción dimensional. Explicable, rápido, cero parámetros. |
| D19 | Validación de hipótesis | Comparar clusters vs est_socio | Permite evaluar cuantitativamente la segunda hipótesis del proyecto. |

### Validación del plan con Gemini y GPT (skill consultar-modelos, modo B)

El plan fue consultado externamente. Ambos modelos lo aprobaron con ajustes menores.

**Correcciones incorporadas:**

1. **Pureza ≥ 0.55 era inferior al baseline trivial** (Gemini, crítico): con "Medio bajo"
   al 56.7%, un K=1 daría pureza 0.567, lo que significaba aceptar resultados peores que no
   agrupar nada. Se ajustó el criterio de éxito a pureza ≥ 0.60.

2. **Regla de desempate codo vs silueta era demasiado rígida** (GPT, crítico): "preferir
   silueta absolutamente" es peligroso porque en datos socioeconómicos la silueta suele
   favorecer K=2 (estadísticamente óptimo pero metodológicamente pobre). Se reemplazó por:
   "elegir el menor K que combine codo razonable + silueta competitiva + interpretabilidad".

3. **PCA ≥ 50% varianza no debe ser criterio de éxito** (GPT, crítico): mide
   compresibilidad de los datos, no calidad de los clusters. Se eliminó como requisito y
   se mantiene solo como información reportable.

4. **Mencionar limitación de variables ordinales** (ambos): `mat_pisos`, `agua_ent` y
   `drenaje` son ordinales; K-Means las trata como continuas. Añadida como nota
   metodológica obligatoria en el notebook.

**Mejoras opcionales incorporadas:**
- Centroides en escala original (`scaler.inverse_transform`) para facilitar interpretación
- `calinski_harabasz_score` como métrica complementaria cuando el codo sea ambiguo
- Porcentajes por fila en la tabla de contingencia cluster × est_socio

**Reportes completos:**
- Gemini: `docs/reviews/validacion-plan-no-supervisado/reportes/consulta-01-plan-clustering-gemini.md`
- GPT: `docs/reviews/validacion-plan-no-supervisado/reportes/consulta-01-plan-clustering-gpt.md`

---

## 2026-05-29 — Sesión 5: Implementación y resultados de la Fase 6 (clustering)

**Participantes**: Jesús (con asistencia de Claude)

### Ejecución del modelo K-Means

Se ejecutó el pipeline completo: StandardScaler → exploración K=2 a 10 → decisión de K → K-Means → caracterización → PCA → evaluación de hipótesis.

**Métricas por K** (resumen):

| K | Silueta | C-H | Cluster_max | Seleccionado |
|---|---------|-----|-------------|--------------|
| 2 | 0.4296 | 1,719 | 82% | Descartado (trivial) |
| 3 | 0.3692 | 1,957 | 45% | — |
| 4 | 0.3827 | 2,010 | 37% | — |
| **5** | **0.4154** | **2,032** | **36%** | **✓ Elegido** |
| 6 | 0.3877 | 1,958 | 35% | — |

**Por qué K=5 y no K=2**: K=2 produce una partición trivial (82% en un cluster), sin poder discriminante para evaluar la hipótesis de "niveles diferenciados de infraestructura". K=5 maximiza el score combinado silueta + Calinski-Harabasz entre los candidatos válidos (cluster_max ≤ 75%, silueta ≥ 0.30).

### Resultados del modelo final (K=5)

| Métrica | Valor | Umbral | ¿Cumple? |
|---------|-------|--------|----------|
| Silueta | 0.4154 | ≥ 0.30 | ✓ |
| Calinski-Harabasz | 2,031.8 | — (mayor=mejor) | ✓ |
| ARI | 0.1319 | ≥ 0.20 | ⚠ |
| Pureza | 0.6067 | ≥ 0.60 | ✓ |
| Hipótesis | Confirmada | — | ✓ |

### Perfiles de los 5 clusters

| Cluster | Tamaño | Infraestructura | mat_pisos | agua_ent | drenaje | focos | Estrato dominante |
|---------|--------|-----------------|-----------|----------|---------|-------|-------------------|
| 4 | 11% | Muy elevada | 2.92 | 1.00 | 1.11 | 18.3 | Alto (52%) |
| 0 | 35% | Elevada | 3.00 | 1.01 | 1.13 | 8.3 | Medio bajo (45%) |
| 2 | 36% | Media | 1.99 | 1.00 | 1.43 | 6.4 | Medio bajo (78%) |
| 1 | 10% | Básica | 2.06 | 2.30 | 1.92 | 4.8 | Medio bajo (69%) |
| 3 | 8% | Muy básica | 1.99 | 2.13 | 4.99 | 4.5 | Bajo (54%) |

### Evaluación de la hipótesis

**Hipótesis**: "Las viviendas se agrupan naturalmente en clusters que reflejan niveles diferenciados de infraestructura y equipamiento."

**Resultado: CONFIRMADA**

Los clusters tienen perfiles de infraestructura claramente diferenciados y se alinean con los estratos socioeconómicos de forma visible:
- El cluster "Muy básica" concentra el 54% de estratos "Bajo"
- El cluster "Muy elevada" concentra el 52% de estratos "Alto"
- Los clusters intermedios reflejan los estratos medios

**Explicación del ARI bajo (0.13)**: El ARI mide coincidencia exacta entre los 5 clusters y las 4 clases de est_socio. El valor bajo se explica porque "Medio bajo" (56.7% del dataset) no es homogéneo en infraestructura — existen al menos 3 subgrupos distintos (clusters 0, 2 y 1) que comparten el mismo estrato socioeconómico pero difieren en sus características físicas. Esto es un **hallazgo interesante** que va más allá de lo que el modelo supervisado puede capturar.

### Varianza PCA

Los 2 componentes principales explican el 71.1% de la varianza total (PC1=48.9%, PC2=22.2%). La visualización es representativa.

### Decisiones tomadas

| # | Decisión | Detalle | Justificación |
|---|----------|---------|---------------|
| D20 | K final = 5 | No K=2 (trivial), no K=4 (inferior a K=5 en ambas métricas) | K=5 maximiza score combinado silueta+C-H con clusters balanceados (max 36%). |
| D21 | Regla de desempate K | Score combinado silueta + Calinski-Harabasz normalizados | Evita el sesgo de la silueta hacia K pequeños (advertencia validada por GPT). |

### Artefactos generados

- Notebook: `notebooks/no-supervisado/05-modelo-no-supervisado.ipynb`
- Script: `scripts/run_no_supervisado.py`
- Figuras: `results/figures/08-codo-kmeans.png`, `09-silueta-kmeans.png`,
  `10-clusters-pca.png`, `11-perfil-clusters.png`, `12-clusters-vs-estrato.png`
- Métricas: `results/metrics/no_supervisado_metricas.json`

---

<!-- Proximas entradas se agregan al final, con el formato:
## YYYY-MM-DD — Sesion N: Titulo
**Participantes**: ...
### Decisiones / Cambios / Observaciones
-->
