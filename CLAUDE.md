# CLAUDE.md — Proyecto Final de Mineria de Datos 2026-2

> Materia: Mineria de Datos | Profesor: Ing. Hector Bautista Vazquez
> Metodologia: KDD (Knowledge Discovery in Databases)
> Dataset: ENIGH 2024 — viviendas.csv (INEGI)
> Idioma principal: es (configurado en `.claude/rules/idioma.md`)

## Objetivo del proyecto

Aplicar un algoritmo **supervisado** (clasificacion) y un algoritmo **no supervisado** (clustering)
sobre el dataset de viviendas de la ENIGH 2024 del INEGI, siguiendo la metodologia KDD,
para hacer prediccion de casos y descubrimiento de patrones.

## Entregables

1. **PDF** con desarrollo del proyecto (fases KDD completas)
2. **Notebook Python** con evidencias de ejecucion
3. **Presentacion** para exposicion en clase

## Estructura del proyecto

```
Proyecto MD/
├── CLAUDE.md                        # Este archivo — instrucciones del proyecto
├── README.md                        # Descripcion general y guia de uso
├── .gitignore
├── data/
│   ├── raw/                         # Datos originales sin modificar
│   │   └── viviendas.csv            # Dataset ENIGH 2024 (90,324 registros, 82 columnas)
│   ├── processed/                   # Datos limpios y transformados
│   └── external/                    # Datos adicionales de referencia
├── notebooks/                       # Jupyter notebooks del proyecto
│   ├── exploracion/                 # EDA, correlaciones, seleccion de variables
│   ├── supervisado/                 # Algoritmo supervisado (clasificacion)
│   └── no-supervisado/              # Algoritmo no supervisado (clustering)
├── results/                         # Resultados generados
│   ├── figures/                     # Graficas, matrices de confusion, curvas ROC
│   ├── models/                      # Modelos entrenados serializados
│   └── metrics/                     # Metricas de evaluacion exportadas
├── references/                      # Material de referencia
│   ├── diego-limpieza.ipynb         # Notebook de limpieza del proyecto de Diego
│   └── diego-modelos.ipynb          # Notebook de modelos del proyecto de Diego
├── docs/
│   ├── knowledge/                   # Base de conocimiento del proyecto
│   │   ├── INDEX.md                 # Indice obligatorio
│   │   ├── dataset/                 # Documentacion del dataset ENIGH
│   │   ├── methodology/             # Metodologia KDD, algoritmos
│   │   └── technology/              # Stack tecnico (Python, sklearn, etc.)
│   ├── plans/                       # Plan maestro y sub-planes
│   └── entregables/                 # Borradores de PDF y presentacion
├── scripts/                         # Scripts auxiliares
├── .claude/
│   ├── rules/                       # Reglas compartidas
│   ├── agents/                      # Agentes especializados
│   ├── skills/                      # Skills disponibles
│   ├── commands/                    # Comandos personalizados
│   └── context/
│       └── reminders.md             # Contexto auto-inyectado
└── setup/
    └── mcp-catalog.md
```

## Progreso y plan maestro

**El desarrollo completo del proyecto, decisiones tomadas y siguiente paso se documentan en
[`PLAN-MAESTRO.md`](PLAN-MAESTRO.md) en la raiz del repositorio.** Consultarlo siempre al
inicio de cada sesion para conocer el estado actual.

| Fase | Estado |
|------|--------|
| 1-2. Identificacion y seleccion | **Completado** |
| 3. Pre-procesamiento | **Completado** |
| 4. Transformacion | **Completado** |
| 5. Modelo supervisado | **Completado** |
| 6. Modelo no supervisado | Pendiente |
| 7. Conclusiones | Pendiente |

### Decisiones ya tomadas

- **Entidad**: Nuevo Leon (19) — 3,767 registros
- **Etiqueta supervisado**: `est_socio` (estrato socioeconomico, 4 clases)
- **Atributos candidatos**: `mat_pisos`, `num_cuarto`, `agua_ent`, `drenaje`, `focos`
- **Hipotesis**: las caracteristicas fisicas predicen el estrato con >65% de precision;
  las viviendas se agrupan en clusters por nivel de infraestructura

## Dataset: viviendas.csv

- **Fuente**: ENIGH 2024 (INEGI)
- **Registros**: 90,324 viviendas
- **Columnas**: 82 variables
- **Campo de filtro**: `ubica_geo` (primeros 2 digitos = clave de entidad federativa)
- **Documentacion detallada**: `docs/knowledge/dataset/`

## Trabajo previo reutilizable (Diego)

Un companero (Diego) realizo un proyecto con el mismo dataset para otra materia.
Su trabajo esta en `references/` y aporta:

- **Limpieza de datos** (`diego-limpieza.ipynb`): tratamiento de nulos, conversion de tipos,
  creacion de variable bandera para antiguedad
- **Modelos** (`diego-modelos.ipynb`): regresion (no aplica directamente a nuestro proyecto),
  pero la metodologia de preprocesamiento, encoding y division train/test es reutilizable
- **Importante**: Diego hizo REGRESION (prediccion de renta). Nosotros necesitamos
  CLASIFICACION (supervisado) y CLUSTERING (no supervisado)

## Stack tecnico

- **Python 3.x** con Jupyter Notebooks
- **Librerias principales**: pandas, numpy, matplotlib, seaborn, scikit-learn
- **Entorno**: Google Colab o local

## Reglas

| Regla | Archivo | Que define |
|-------|---------|------------|
| Organizacion | `.claude/rules/organizacion.md` | Estructura obligatoria |
| Idioma | `.claude/rules/idioma.md` | Espanol + acentos |
| Seguridad | `.claude/rules/seguridad.md` | OWASP, secretos |
| Calidad | `.claude/rules/calidad.md` | Convenciones, testing |

## Gestion del conocimiento

- **Documentacion del dataset**: `docs/knowledge/dataset/`
- **Metodologia**: `docs/knowledge/methodology/`
- **Consultar**: `/consultar-conocimiento [tema]`
- **Siempre actualizar INDEX.md** al agregar o eliminar documentos

## Plan maestro

**Ver [`PLAN-MAESTRO.md`](PLAN-MAESTRO.md) en la raiz** para el plan detallado, decisiones
tomadas, subplanes por fase, y el siguiente paso a ejecutar.
