# Contexto del proyecto — Mineria de Datos 2026-2

> Auto-cargado al inicio de sesion.
> Ultima actualizacion: 2026-05-29

---

## Que es este proyecto

Proyecto final de **Mineria de Datos** (semestre 2026-2, profesor Ing. Hector Bautista Vazquez).
Aplicar metodologia **KDD** con un algoritmo **supervisado** (clasificacion) y uno **no supervisado**
(clustering) sobre datos de la **ENIGH 2024** del INEGI.

## Estado actual

- **Fases 1-2**: COMPLETADAS (identificacion + seleccion)
- **Fases 3-5**: BORRADOR (companeros hicieron primer intento, requiere correcciones criticas)
- **Fase 6**: Pendiente (clustering)
- **Plan maestro**: **`PLAN-MAESTRO.md` en la raiz del repositorio** — consultar SIEMPRE al inicio
- **Decisiones tomadas**: Nuevo Leon (19), etiqueta `est_socio`, 5 atributos confirmados, 3,767 registros
- **Problema critico**: preprocesamiento discretizo variables + one-hot encoding ordinal → 54% accuracy
- **Dataset de trabajo**: `data/processed/viviendas_nuevo_leon.csv`
- **Entregables**: .md en `docs/entregables/` (PDF al final). Notebooks de algoritmos como Google Colab

## Dataset

- **Archivo**: `data/raw/viviendas.csv` (ENIGH 2024, 90,324 registros, 82 columnas)
- **Documentacion completa**: `docs/knowledge/dataset/viviendas-enigh-2024.md`
- **Filtro**: por `ubica_geo` (primeros 2 digitos = clave de entidad federativa)
- **Maximo 5 atributos** para los modelos

## Trabajo previo reutilizable (Diego)

- `references/diego-limpieza.ipynb` — limpieza del mismo dataset
- `references/diego-modelos.ipynb` — modelos de regresion (referencia de metodologia)
- **Detalle**: `docs/knowledge/dataset/trabajo-previo-diego.md`
- **Clave**: Diego hizo REGRESION. Nosotros hacemos CLASIFICACION + CLUSTERING.

## Estructura clave

```
data/raw/          → viviendas.csv (original)
data/processed/    → datos limpios (se generan en Fase 3)
notebooks/         → Jupyter notebooks por fase
results/           → graficas, modelos, metricas
docs/knowledge/    → base de conocimiento (consultar INDEX.md)
PLAN-MAESTRO.md    → PLAN MAESTRO (raiz) — estado, decisiones, siguiente paso
docs/plans/        → subplanes detallados por fase
references/        → notebooks de Diego
```

## Entregables

1. PDF con desarrollo del proyecto (fases KDD)
2. Notebook Python con evidencias
3. Presentacion para exposicion

## Skills utiles

| Skill | Uso |
|-------|-----|
| `/consultar-conocimiento` | Consultar la base de conocimiento del proyecto |
| `/generar-informe` | Generar informe de estado del proyecto |
| `/prompt-contract` | Contrato antes de implementar algo complejo |
| `/agent-review` | Revision automatica post-implementacion |

## Reglas vigentes

- Idioma: espanol con acentos obligatorios (`idioma.md`)
- Organizacion: estructura de directorios obligatoria (`organizacion.md`)
- Calidad: prompt-contract antes de implementar, agent-review despues (`calidad.md`)
- Seguridad: no hardcodear secretos (`seguridad.md`)
