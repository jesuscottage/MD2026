# Plan maestro — Proyecto Final Mineria de Datos 2026-2

> Ultima actualizacion: 2026-05-29
> Este archivo es la guia central del proyecto. Cada fase tiene un subplan
> detallado en `docs/plans/` que se crea conforme avanza el desarrollo.

---

## Vision general

```
Fase 1-2          Fase 3            Fase 4          Fase 5           Fase 6          Fase 7
Identificacion    Pre-proceso       Transformacion  Supervisado      No supervisado  Entregables
y seleccion       y limpieza                        (clasificacion)  (clustering)
    |                 |                 |                |                |               |
    v                 v                 v                v                v               v
 Subplan 01        Subplan 02        Subplan 03      Subplan 04       Subplan 05      Subplan 06
```

## Estado general

| # | Fase | Subplan | Estado |
|---|------|---------|--------|
| 1-2 | Identificacion del universo y seleccion de datos | `docs/plans/01-identificacion-y-seleccion.md` | **Completado** |
| 3 | Pre-procesamiento y limpieza | `docs/plans/02-correccion-fases-3-5.md` | **Completado** |
| 4 | Transformacion (particionamiento) | `docs/plans/02-correccion-fases-3-5.md` | **Completado** |
| 5 | Modelo supervisado (clasificacion) | `docs/plans/02-correccion-fases-3-5.md` | **Completado** |
| 6 | Modelo no supervisado (clustering) | `docs/plans/05-no-supervisado.md` | **Completado** |
| 7 | Conclusiones y entregables finales | `docs/plans/06-entregables.md` | Pendiente |

---

## Fase 1-2: Identificacion del universo y seleccion de datos

**Objetivo**: Definir el alcance completo de los datos con los que se trabajara.

**Decisiones tomadas**: Nuevo Leon (19), etiqueta `est_socio`, 5 atributos confirmados
con matriz de correlacion, total de 3,767 registros (sin submuestreo).

**Artefactos generados**:
- Dataset filtrado: `data/processed/viviendas_nuevo_leon.csv` (3,767 x 8)
- Figuras: `results/figures/01-*.png`, `02-*.png`, `03-*.png`
- Entregables: `docs/entregables/01-identificacion-universo.md`, `02-seleccion-datos.md`

**Subplan**: `docs/plans/01-identificacion-y-seleccion.md`

**Siguiente fase**: Fase 3 (Pre-procesamiento y limpieza)

---

## Fase 3: Pre-procesamiento y limpieza — COMPLETADO

**Objetivo**: Obtener un dataset limpio y listo para modelar.

**Tareas completadas**:
- [x] Cargar dataset y filtrar Nuevo Leon (3,767 registros)
- [x] Seleccionar 8 columnas de trabajo
- [x] Convertir columnas a numerico
- [x] Verificar nulos en dataset de NL (13 nulos en `focos`)
- [x] Eliminar nulos (3,767 → 3,754)
- [x] Verificar duplicados (0 encontrados)
- [x] Verificar rangos validos de cada variable
- [x] Detectar y eliminar outliers de `focos` (4 registros con focos > 50) → 3,750
- [x] **Mantener `focos` y `num_cuarto` como numericos (NO discretizar)**
- [x] EDA post-limpieza: boxplots por estrato, verificacion de monotonicidad
- [x] Exportar dataset limpio

**Artefactos**:
- Notebook: `notebooks/exploracion/02-preprocesamiento.ipynb`
- Dataset limpio: `data/processed/viviendas_nl_limpio.csv` (3,750 x 8)
- Figura: `results/figures/04-boxplots-por-estrato.png`

---

## Fase 4: Transformacion — COMPLETADO

**Objetivo**: Preparar los conjuntos de entrenamiento y prueba.

**Tareas completadas**:
- [x] Separacion de features (X = 5 atributos) y etiqueta (y = est_socio)
- [x] **NO aplicar one-hot encoding** — variables mantenidas como numericas/ordinales
- [x] Train/test split 80/20, estratificado por est_socio, random_state=42
- [x] Verificar distribucion de clases en train y test

**Artefactos**:
- Integrado en: `notebooks/supervisado/04-modelo-supervisado.ipynb`

---

## Fase 5: Modelo supervisado (clasificacion) — COMPLETADO

**Objetivo**: Entrenar, evaluar e iterar un modelo de clasificacion.

**Tareas completadas**:
- [x] Baseline trivial (DummyClassifier): 56.8% accuracy
- [x] RF base (n_estimators=100, class_weight='balanced'): 56.9% accuracy, 0.538 macro F1
- [x] RF optimizado (GridSearchCV, 864 combinaciones × 5 folds): 57.2% accuracy, 0.556 macro F1
- [x] GB optimizado (GridSearchCV): 65.1% accuracy, 0.548 macro F1
- [x] Tabla comparativa de todas las iteraciones
- [x] Matriz de confusion del mejor modelo
- [x] Curva ROC multiclase
- [x] Feature importance
- [x] Analisis de errores (confusion entre clases adyacentes)
- [x] Evaluacion de hipotesis (confirmada: 65.1%, objetivo 65%)

**Resultados finales**:

| Modelo | Accuracy | Macro F1 | Balanced Accuracy |
|--------|----------|----------|-------------------|
| Baseline | 56.8% | 0.181 | 0.250 |
| RF optimizado | 57.2% | **0.556** | **0.632** |
| GB optimizado | **65.1%** | 0.548 | 0.520 |

**Mejora sobre modelo anterior**: de 54% a 65.1% (+11.1 pp en accuracy)

**Artefactos**:
- Notebook: `notebooks/supervisado/04-modelo-supervisado.ipynb`
- Figuras: `results/figures/05-matriz-confusion.png`, `06-curva-roc.png`, `07-feature-importance.png`
- Metricas: `results/metrics/supervisado_metricas.json`

**Subplan**: `docs/plans/02-correccion-fases-3-5.md`

---

## Fase 6: Modelo no supervisado (clustering) — COMPLETADO

**Objetivo**: Descubrir patrones y agrupaciones en los datos.

**Resultados**:

| Métrica | Valor | ¿Cumple umbral? |
|---------|-------|----------------|
| K final | 5 | — |
| Silueta | 0.4154 | ✓ (≥ 0.30) |
| Calinski-Harabasz | 2,031.8 | — (mayor = mejor) |
| ARI | 0.1319 | ⚠ (< 0.20) |
| Pureza | 0.6067 | ✓ (≥ 0.60) |
| Hipótesis confirmada | Sí | ✓ |

**Perfiles de clusters** (K=5):
- Cluster "Muy elevada" (11%): focos=18, num_cuarto=6 → 52% Alto
- Cluster "Elevada" (35%): materiales buenos, servicios → 33% Medio alto, 21% Alto
- Cluster "Media" (36%): agua/drenaje pero materiales básicos → 78% Medio bajo
- Cluster "Básica" (10%): servicios irregulares → 69% Medio bajo, 29% Bajo
- Cluster "Muy básica" (8%): sin drenaje público → 54% Bajo

**Hallazgo relevante**: "Medio bajo" no es homogéneo en infraestructura — 3 subgrupos distintos.

**Artefactos**:
- Notebook: `notebooks/no-supervisado/05-modelo-no-supervisado.ipynb`
- Script: `scripts/run_no_supervisado.py`
- Figuras: `results/figures/08-*.png` a `12-*.png`
- Métricas: `results/metrics/no_supervisado_metricas.json`

**Subplan**: `docs/plans/05-no-supervisado.md` (completado 2026-05-29)

---

## Fase 7: Conclusiones y entregables

**Objetivo**: Consolidar todo en los entregables finales.

**Entregables**:
1. PDF del desarrollo del proyecto (todas las fases KDD)
2. Notebook Python con evidencias de ejecucion
3. Presentacion para exposicion en clase

**Tareas**:
- Conclusiones individuales por integrante
- Conclusiones de grupo
- Compilacion del PDF
- Creacion de la presentacion
- Revision final

**Subplan**: `docs/plans/06-entregables.md` (se crea al iniciar esta fase)

---

## Registro de decisiones

> Se actualiza conforme se toman decisiones en cada fase.

| # | Decision | Valor | Fecha | Justificacion |
|---|----------|-------|-------|---------------|
| D1 | Entidad federativa | **Nuevo Leon (19)** | 2026-05-26 | 3,767 registros, buena diversidad en los 4 estratos socioeconomicos (10%/57%/20%/14%), contrastes urbano-rurales. Se descarto Veracruz por desbalance severo (85% en estratos bajo y medio bajo, solo 2.8% alto). |
| D2 | Variable etiqueta (supervisado) | **`est_socio`** (estrato socioeconomico, 4 clases) | 2026-05-26 | 4 clases con distribucion razonable. Permite pregunta: "Se puede predecir el estrato socioeconomico a partir de las caracteristicas fisicas de la vivienda?" |
| D3 | Hipotesis | Ver texto completo abajo | 2026-05-26 | Cubre tanto supervisado (prediccion) como no supervisado (agrupacion natural) |
| D4 | Atributos seleccionados (5) | `mat_pisos`, `num_cuarto`, `agua_ent`, `drenaje`, `focos` | 2026-05-26 | Confirmados con matriz de correlacion: |r| entre 0.32 y 0.52 con est_socio. Capturan dimensiones diferentes sin redundancia excesiva. |
| D4b | Tamano de muestra | Total: 3,767 registros (sin submuestreo) | 2026-05-26 | Tamano manejable, no se pierde informacion, clases minoritarias se preservan. |
| D4c | Estrategia de entregables | Escribir cada seccion como .md en `docs/entregables/`, renderizar a PDF al final | 2026-05-26 | Permite edicion incremental, versionado en git, y compilacion final en un solo paso. |
| D5 | Algoritmo supervisado | **Random Forest + Gradient Boosting** | 2026-05-29 | RF elegido por manejo nativo de ordinales. GB como comparacion. GB logro 65.1% accuracy, RF 0.556 macro F1. |
| D5b | Formato de entrega de algoritmos | **Google Colab notebooks** | 2026-05-29 | Los notebooks de algoritmos se entregan como Colab, no como .ipynb locales. |
| D6 | Algoritmo no supervisado | **K-Means** | 2026-05-29 | Cumple requisitos del profesor (codo + silueta). Estándar académico. Validado por Gemini y GPT. |
| D9 | Eliminar discretizacion | Mantener `focos` y `num_cuarto` como numericos | 2026-05-29 | Preserva informacion de magnitud. Validado por Gemini y GPT. |
| D10 | Eliminar one-hot encoding | Todas las variables como numericas | 2026-05-29 | Variables ordinales mantienen orden natural. RF opera con particiones binarias. |
| D11 | Outliers | Eliminar 4 registros con focos > 50 | 2026-05-29 | Valores implausibles (60, 60, 60, 99). Impacto: 0.1% del dataset. |
| D12 | Metrica principal | Macro F1 (no accuracy) | 2026-05-29 | Accuracy enganosa con clases desbalanceadas. Macro F1 pesa todas las clases por igual. |
| D13 | Hipotesis | Confirmada (65.1% > 65%) | 2026-05-29 | El modelo supera el umbral propuesto en la hipotesis. |

### Hipotesis completa (D3)

> "Las caracteristicas fisicas de la vivienda (materiales de construccion, numero de cuartos,
> servicios disponibles) permiten predecir el estrato socioeconomico con una precision superior
> al 65%. Ademas, las viviendas se agrupan naturalmente en clusters que reflejan niveles
> diferenciados de infraestructura y equipamiento."

---

## Notas

- Los subplanes se crean **conforme se inicia cada fase**, no antes
- Cada subplan contiene checkboxes detallados para tracking granular
- Este archivo (`PLAN-MAESTRO.md` en la raiz) es la **fuente de verdad** del estado del proyecto
- El notebook de Diego (`references/`) se consulta como referencia de limpieza
