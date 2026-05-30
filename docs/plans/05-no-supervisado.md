---
title: Subplan 05 — Modelo no supervisado (clustering)
date: 2026-05-29
status: completado
validado: consenso multi-agente (2026-05-29)
---

# Subplan 05 — Modelo no supervisado (clustering)

## Contexto

Las fases 1-5 están completadas. La segunda parte de la hipótesis del proyecto propone que
las viviendas se agrupan naturalmente en clusters que reflejan niveles diferenciados de
infraestructura y equipamiento.

Este plan implementa K-Means sobre los mismos 5 atributos del modelo supervisado para
descubrir esas agrupaciones y evaluar la hipótesis.

**Decisiones de diseño ya tomadas** (ver BITACORA.md, Sesión 4):
- Algoritmo: K-Means (D15)
- Escalamiento: StandardScaler antes de K-Means (D16)
- Rango de K: 2 a 10 (D17)
- Visualización: PCA a 2 componentes (D18)
- Validación de hipótesis: comparar clusters vs est_socio real (D19)

**Dataset de entrada**: `data/processed/viviendas_nl_limpio.csv` (3,750 x 8)
**Variables de clustering**: `mat_pisos`, `num_cuarto`, `agua_ent`, `drenaje`, `focos`
**Notebook de entrega**: `notebooks/no-supervisado/05-modelo-no-supervisado.ipynb`

---

## Paso 1: Preparación de datos

- [x] 1.1. Cargar dataset limpio (`viviendas_nl_limpio.csv`)
- [x] 1.2. Seleccionar las 5 variables de clustering (X)
- [x] 1.3. Aplicar `StandardScaler` — justificar en el notebook por qué es necesario
       para K-Means (distancia euclidiana sensible a escala)
- [x] 1.4. Verificar que el escalamiento es correcto (media ≈ 0, std ≈ 1 por variable)

---

## Paso 2: Método del codo (elección de K)

- [x] 2.1. Iterar K de 2 a 10
- [x] 2.2. Para cada K: entrenar `KMeans(n_clusters=K, random_state=42, n_init=10)` y
       registrar la inercia (WCSS — Within-Cluster Sum of Squares)
- [x] 2.3. Graficar curva del codo (K en eje X, inercia en eje Y)
- [x] 2.4. Identificar el "codo" visualmente — punto donde la reducción de inercia
       se vuelve marginal
- [x] 2.5. Documentar K candidato según el codo

---

## Paso 3: Métrica de Silueta (validación de K)

- [x] 3.1. Para cada K de 2 a 10: calcular `silhouette_score` promedio y `calinski_harabasz_score`
       (Calinski-Harabasz complementa la silueta cuando el codo es visualmente ambiguo)
- [x] 3.2. Graficar coeficiente de silueta vs K
- [x] 3.3. Identificar el K que maximiza la silueta
- [x] 3.4. **Decidir K final**: elegir el **menor K** que combine codo razonable + silueta
       competitiva + interpretabilidad sustantiva. La silueta NO es criterio absoluto
       (en datos socioeconómicos suele favorecer K=2 que es estadísticamente óptimo
       pero metodológicamente pobre).

---

## Paso 4: Entrenamiento con K final

- [x] 4.1. Entrenar `KMeans(n_clusters=K_final, random_state=42, n_init=10)`
- [x] 4.2. Asignar etiquetas de cluster al dataset original (sin escalar)
- [x] 4.3. Verificar tamaño de clusters — ninguno debe tener menos del 5% de registros
       (~188 registros). Si ocurre, documentarlo y considerar K-1.
- [x] 4.4. Calcular y reportar las métricas finales:
  - Inercia del modelo final
  - Silueta promedio del modelo final
  - Tamaño de cada cluster (n y %)

---

## Paso 5: Caracterización de clusters

- [x] 5.1. Obtener centroides en escala original con `scaler.inverse_transform(kmeans.cluster_centers_)`
       y calcular la media de cada atributo por cluster
- [x] 5.2. Ordenar clusters por nivel de infraestructura (de menor a mayor calidad)
- [x] 5.3. Asignar etiqueta descriptiva a cada cluster:
       ej. "Infraestructura muy básica", "Básica", "Media", "Elevada"
- [x] 5.4. Crear tabla de perfil de clusters con promedios por variable

---

## Paso 6: Visualización

- [x] 6.1. Aplicar `PCA(n_components=2)` sobre los datos escalados
- [x] 6.2. Reportar varianza explicada por los 2 componentes (objetivo: idealmente > 60%)
- [x] 6.3. Gráfico de dispersión 2D coloreado por cluster (scatter plot con centroides marcados)
- [x] 6.4. Gráfico adicional: boxplots de cada variable por cluster (sin escalar)
       para visualizar la caracterización

---

## Paso 7: Evaluación de la hipótesis

- [x] 7.1. Crear tabla de contingencia: cluster × est_socio con **conteos y porcentajes por fila**
       (distribución real de estratos dentro de cada cluster)
- [x] 7.2. Graficar distribución de est_socio por cluster (barras apiladas porcentuales)
- [x] 7.3. Evaluar alineación clusters-estratos:
       ¿el cluster de "baja infraestructura" concentra los estratos bajos?
       ¿el de "alta infraestructura" concentra los estratos altos?
- [x] 7.4. Calcular métrica de alineación:
       **Pureza de clustering** o **Adjusted Rand Index (ARI)** como indicador cuantitativo
- [x] 7.5. Redactar conclusión: ¿se confirma la segunda hipótesis?

---

## Paso 8: Exportación y documentación

- [x] 8.1. Exportar figuras a `results/figures/`:
  - `08-codo-kmeans.png`
  - `09-silueta-kmeans.png`
  - `10-clusters-pca.png`
  - `11-perfil-clusters.png`
  - `12-clusters-vs-estrato.png`
- [x] 8.2. Exportar métricas a `results/metrics/no_supervisado_metricas.json`:
  - K final, inercia, silueta, ARI, tamaños de clusters
- [ ] 8.3. Escribir `docs/entregables/06-no-supervisado.md`

---

## Criterios de éxito

| # | Criterio | Meta |
|---|----------|------|
| 1 | Silueta del modelo final | ≥ 0.30 (clusters bien definidos) |
| 2 | Clusters interpretables | Cada cluster tiene un perfil de infraestructura claro |
| 3 | Alineación con est_socio | ARI ≥ 0.20 o pureza ≥ 0.60 (nota: baseline trivial K=1 daría pureza 0.567) |
| 4 | Ningún cluster diminuto | Todos con ≥ 5% de registros |
| 5 | Varianza PCA | Reportar (informativo, no criterio de aprobación) |
| 6 | Requisitos del profesor | Codo, silueta, iteraciones, interpretación, hipótesis |

---

## Notas de diseño

- El clustering se hace **sin ver `est_socio`** — no supervisado por definición
- La comparación con `est_socio` es solo para validar la hipótesis *a posteriori*
- Si K_final ≠ 4: documentar y analizar qué significa la diferencia respecto a los estratos
- Si silueta final < 0.25: contemplar probar `MiniBatchKMeans` o ajustar K
- **Limitación metodológica a documentar**: `mat_pisos`, `agua_ent` y `drenaje` son variables
  ordinales; K-Means las trata como numéricas continuas (asume intervalos equidistantes entre
  categorías). Para el objetivo exploratorio del proyecto y la baja dimensionalidad, esta
  aproximación es aceptable. Debe mencionarse explícitamente en el notebook.
