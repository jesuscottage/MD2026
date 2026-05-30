# Validación del plan de clustering (Fase 6) — Proyecto Minería de Datos

## Tu rol

Eres un **científico de datos senior** con amplia experiencia en **clustering, metodología KDD
y proyectos académicos de minería de datos**.

## Proyecto

**Proyecto Final Minería de Datos 2026-2** — Clasificación y clustering de viviendas ENIGH 2024
con metodología KDD. Materia: Minería de Datos, Profesor: Ing. Héctor Bautista Vázquez.

## Contexto

Se analiza la encuesta de viviendas ENIGH 2024 del INEGI, filtrada para el estado de Nuevo León:
- **3,750 registros** (después de limpieza: 3,767 − 13 nulos en `focos` − 4 outliers en `focos` > 50)
- **5 atributos de trabajo**:
  - `mat_pisos`: ordinal 1-3 (1=tierra, 2=cemento, 3=madera/mosaico)
  - `num_cuarto`: numérico entero (número total de cuartos)
  - `agua_ent`: ordinal 1-3 (1=dentro de la vivienda, 2=en el patio, 3=no tiene)
  - `drenaje`: ordinal 1-5 (1=red pública, 2=fosa séptica, ..., 5=no tiene)
  - `focos`: numérico (total de focos en la vivienda, rango 0-25 post-limpieza)
- **Variable etiqueta** (solo para supervisado, NO se usa en clustering): `est_socio`
  - 4 clases: 1=bajo (9.8%), 2=medio bajo (56.7%), 3=medio alto (19.8%), 4=alto (13.8%)
- **Restricción del profesor**: máximo 5 atributos en los modelos

### Progreso del proyecto

Las fases 1-5 están completadas:
- F1-2: Identificación del universo y selección de datos
- F3: Preprocesamiento (limpieza, outliers, EDA)
- F4: Transformación (split 80/20 estratificado)
- F5: Modelo supervisado — Gradient Boosting con GridSearchCV alcanzó **65.1% accuracy**
  (hipótesis >65% confirmada). Random Forest optimizado: 57.2% accuracy, 0.556 macro F1.

### Hipótesis de la Fase 6

"Las viviendas se agrupan naturalmente en clusters que reflejan niveles diferenciados de
infraestructura y equipamiento."

### Requisitos explícitos del profesor para la Fase 6

- Justificación de la elección del algoritmo
- Método del codo para elegir K
- Métrica de Silueta para validar clusters
- Iteraciones hasta resultado satisfactorio
- Explicación de resultados y evaluación de la hipótesis

## Información del proyecto relevante

### Plan de clustering (docs/plans/05-no-supervisado.md)

```
Algoritmo elegido: K-Means
Escalamiento: StandardScaler antes de K-Means
Dataset de entrada: viviendas_nl_limpio.csv (3,750 x 8)
Variables: mat_pisos, num_cuarto, agua_ent, drenaje, focos

PASO 1: Preparación
- Cargar dataset limpio
- Seleccionar 5 variables (X)
- Aplicar StandardScaler (justificación: K-Means usa distancia euclidiana, sensible a escala)
- Verificar escalamiento correcto (media ≈ 0, std ≈ 1)

PASO 2: Método del codo
- Iterar K de 2 a 10
- Para cada K: KMeans(n_clusters=K, random_state=42, n_init=10), registrar inercia (WCSS)
- Graficar curva del codo
- Identificar K candidato visualmente

PASO 3: Métrica de Silueta
- Para cada K de 2 a 10: calcular silhouette_score promedio
- Graficar silueta vs K
- Identificar K que maximiza silueta
- Decidir K final: si codo y silueta coinciden → ese K; si difieren → preferir silueta

PASO 4: Entrenamiento con K final
- KMeans(n_clusters=K_final, random_state=42, n_init=10)
- Asignar etiquetas de cluster al dataset original (sin escalar)
- Verificar tamaños: ninguno con < 5% de registros (~188)
- Reportar: inercia, silueta promedio, tamaños de clusters

PASO 5: Caracterización
- Media de cada atributo por cluster (escala original)
- Ordenar clusters por nivel de infraestructura
- Asignar etiqueta descriptiva ("Infraestructura muy básica", "Básica", "Media", "Elevada")

PASO 6: Visualización
- PCA a 2 componentes sobre datos escalados
- Reportar varianza explicada (objetivo: > 50%)
- Scatter plot 2D coloreado por cluster + centroides
- Boxplots de variables por cluster

PASO 7: Evaluación de hipótesis
- Tabla de contingencia: cluster × est_socio
- Distribución de est_socio por cluster (barras apiladas)
- Evaluar alineación: ¿clusters de baja infraestructura → estratos bajos?
- Calcular Pureza de clustering o Adjusted Rand Index (ARI)
- Conclusión sobre la segunda hipótesis

PASO 8: Exportación
- Figuras: 08-codo-kmeans.png, 09-silueta-kmeans.png, 10-clusters-pca.png,
           11-perfil-clusters.png, 12-clusters-vs-estrato.png
- Métricas: no_supervisado_metricas.json
- Entregable: docs/entregables/06-no-supervisado.md

CRITERIOS DE ÉXITO:
- Silueta final ≥ 0.30
- Clusters interpretables (perfil claro de infraestructura)
- ARI ≥ 0.20 o pureza ≥ 0.55
- Ningún cluster con < 5% de registros
- Varianza PCA ≥ 50%
- Cumplir requisitos del profesor
```

### Decisiones de diseño tomadas (de la bitácora del proyecto)

```
D15: K-Means elegido — cumple requisitos del profesor (codo + silueta), estándar académico
D16: StandardScaler — K-Means usa distancia euclidiana, sensible a escala.
     Ejemplo: focos (rango 0-25) dominaría sobre mat_pisos (rango 1-3) sin escalamiento.
     Contraste con RF: invariante a escalamiento por sus particiones binarias.
D17: Rango K=2 a 10 — se espera K=4 (alineado con 4 estratos), pero se deja al codo decidir
D18: PCA elegido sobre t-SNE — más explicable, estándar académico, sin parámetros
D19: Comparación clusters vs est_socio — para evaluar hipótesis a posteriori
```

### Resultados del modelo supervisado (contexto)

```
| Modelo | Accuracy | Macro F1 | Balanced Accuracy |
|--------|----------|----------|-------------------|
| Baseline trivial | 56.8% | 0.181 | 0.250 |
| RF optimizado | 57.2% | 0.556 | 0.632 |
| GB optimizado | 65.1% | 0.548 | 0.520 |

Feature importance (RF):
- drenaje: 0.362 (más discriminante)
- focos: 0.230
- agua_ent: 0.179
- mat_pisos: 0.133
- num_cuarto: 0.096

Monotonía confirmada por estrato:
| Estrato    | mat_pisos | num_cuarto | agua_ent | drenaje | focos |
|------------|-----------|------------|----------|---------|-------|
| Bajo       | 2.02      | 3.67       | 2.03     | 3.39    | 5.04  |
| Medio bajo | 2.31      | 3.61       | 1.22     | 1.70    | 6.70  |
| Medio alto | 2.71      | 4.22       | 1.02     | 1.05    | 8.97  |
| Alto       | 2.93      | 4.98       | 1.00     | 1.00    | 14.22 |
```

## Tarea

Revisa el plan de clustering como revisor metodológico. Evalúa específicamente:

1. **Corrección técnica**: ¿El pipeline (StandardScaler → K-Means → codo → silueta) es correcto?
2. **Elección de K-Means**: ¿Es la mejor opción? ¿DBSCAN o jerárquico aportarían algo relevante?
3. **StandardScaler**: ¿La justificación es correcta y completa?
4. **Rango de K (2 a 10)**: ¿Es apropiado? ¿Hay riesgo de elegir mal?
5. **PCA para visualización**: ¿Es correcto? ¿Hay alternativas más apropiadas?
6. **Métricas** (silueta, ARI/pureza): ¿Son las correctas? ¿Falta alguna?
7. **Evaluación de hipótesis**: ¿La comparación clusters vs est_socio es metodológicamente
   correcta para análisis no supervisado?
8. **Criterios de éxito**: ¿Los umbrales (silueta ≥ 0.30, ARI ≥ 0.20) son realistas?
9. **Puntos ciegos**: ¿Hay algo que el plan no contempla?

## Restricciones

- **Nivel académico**: proyecto estudiantil de pregrado. No sobreingeniería.
- **Máximo 5 atributos**: no se pueden añadir más variables.
- **Entrega**: notebook Google Colab con evidencias de ejecución.
- **Tiempo**: proyecto próximo a entregarse. No incluir experimentos opcionales.

## Formato de respuesta

```
### 1. Evaluación general del plan
[2-3 líneas sobre la solidez general]

### 2. Tabla de revisión por aspecto

| Aspecto | Evaluación | Riesgo | Sugerencia |
|---------|-----------|--------|------------|
| Elección de algoritmo | ✓/⚠/✗ | Alto/Medio/Bajo/Ninguno | [texto] |
| StandardScaler | ... | ... | ... |
| Rango de K | ... | ... | ... |
| PCA | ... | ... | ... |
| Métricas | ... | ... | ... |
| Evaluación de hipótesis | ... | ... | ... |
| Criterios de éxito | ... | ... | ... |

### 3. Hallazgos críticos (si los hay)
[Issues que deben corregirse antes de implementar]

### 4. Sugerencias de mejora (opcionales)
[Mejoras buenas pero no bloqueantes]

### 5. Recomendación final
[¿El plan está listo para implementar? ¿Con qué ajustes?]
```

## Instrucción de output

Proporciona tu reporte completo directamente en tu respuesta, formateado en Markdown.
El usuario lo copiará al archivo correspondiente del proyecto.
