# Plan maestro — Proyecto Final Mineria de Datos 2026-2

> Ultima actualizacion: 2026-05-26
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
| 3 | Pre-procesamiento y limpieza | `docs/plans/02-preprocesamiento.md` | Pendiente |
| 4 | Transformacion (particionamiento) | `docs/plans/03-transformacion.md` | Pendiente |
| 5 | Modelo supervisado (clasificacion) | `docs/plans/04-supervisado.md` | Pendiente |
| 6 | Modelo no supervisado (clustering) | `docs/plans/05-no-supervisado.md` | Pendiente |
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

## Fase 3: Pre-procesamiento y limpieza

**Objetivo**: Obtener un dataset limpio y listo para modelar.

**Tareas principales**:
- Validar completitud de los atributos seleccionados
- Tratar valores nulos (basado en logica documentada del cuestionario ENIGH)
- Corregir errores de codificacion/acentos
- Recodificar variables binarias (1/2 → 1/0)
- Discretizar atributos si es necesario (justificando)

**Artefactos**:
- Notebook: `notebooks/exploracion/02-preprocesamiento.ipynb`
- Dataset limpio: `data/processed/viviendas_limpio.csv`

**Subplan**: `docs/plans/02-preprocesamiento.md` (se crea al iniciar esta fase)

---

## Fase 4: Transformacion

**Objetivo**: Preparar los conjuntos de entrenamiento y prueba.

**Tareas principales**:
- Particionar datos (entrenamiento / prueba)
- Verificar distribucion balanceada de la etiqueta
- Aplicar encoding si es necesario

**Artefactos**:
- Notebook: `notebooks/exploracion/03-transformacion.ipynb`
- Conjuntos train/test en `data/processed/`

**Subplan**: `docs/plans/03-transformacion.md` (se crea al iniciar esta fase)

---

## Fase 5: Modelo supervisado (clasificacion)

**Objetivo**: Entrenar, evaluar e iterar un modelo de clasificacion.

**Requisitos del profesor**:
- Justificar la eleccion del algoritmo
- Matriz de confusion
- Metricas: Accuracy, Precision, Recall, F1-Score
- Curva ROC
- Ajuste de hiperparametros con iteraciones
- Explicacion de resultados y evaluacion de hipotesis

**Artefactos**:
- Notebook: `notebooks/supervisado/04-modelo-supervisado.ipynb`
- Figuras: matrices de confusion, curva ROC en `results/figures/`
- Metricas exportadas en `results/metrics/`

**Subplan**: `docs/plans/04-supervisado.md` (se crea al iniciar esta fase)

---

## Fase 6: Modelo no supervisado (clustering)

**Objetivo**: Descubrir patrones y agrupaciones en los datos.

**Requisitos del profesor**:
- Justificar la eleccion del algoritmo
- Metodo del codo para elegir K
- Metrica de Silueta para validar
- Iteraciones hasta resultado satisfactorio
- Explicacion de resultados y evaluacion de hipotesis

**Artefactos**:
- Notebook: `notebooks/no-supervisado/05-modelo-no-supervisado.ipynb`
- Figuras: grafica del codo, silueta, visualizacion de clusters
- Metricas en `results/metrics/`

**Subplan**: `docs/plans/05-no-supervisado.md` (se crea al iniciar esta fase)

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
| D5 | Algoritmo supervisado | Pendiente | — | Candidatos: Arbol de Decision, Random Forest, KNN, SVM |
| D6 | Algoritmo no supervisado | Pendiente | — | Candidatos: K-Means, DBSCAN, Jerarquico |

### Hipotesis completa (D3)

> "Las caracteristicas fisicas de la vivienda (materiales de construccion, numero de cuartos,
> servicios disponibles) permiten predecir el estrato socioeconomico con una precision superior
> al 70%. Ademas, las viviendas se agrupan naturalmente en clusters que reflejan niveles
> diferenciados de infraestructura y equipamiento."

---

## Notas

- Los subplanes se crean **conforme se inicia cada fase**, no antes
- Cada subplan contiene checkboxes detallados para tracking granular
- Este archivo (`PLAN-MAESTRO.md` en la raiz) es la **fuente de verdad** del estado del proyecto
- El notebook de Diego (`references/`) se consulta como referencia de limpieza
