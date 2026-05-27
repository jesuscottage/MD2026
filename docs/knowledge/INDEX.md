# Indice de conocimiento — Proyecto Mineria de Datos

> Ultima actualizacion: 2026-05-26
> Consultar: `/consultar-conocimiento [tema]`

---

## Categorias

| Carpeta | Contenido |
|---------|-----------|
| `dataset/` | Documentacion del dataset ENIGH 2024 y trabajo previo |
| `methodology/` | Metodologia KDD, algoritmos, metricas |
| `technology/` | Stack tecnico (Python, scikit-learn, etc.) |

---

## Documentos

| ID | Ruta | Titulo | Fecha | Descripcion |
|----|------|--------|-------|-------------|
| D01 | `dataset/viviendas-enigh-2024.md` | Dataset viviendas.csv — ENIGH 2024 | 2026-05-26 | 82 variables, codificacion, valores especiales, entidades federativas |
| D02 | `dataset/trabajo-previo-diego.md` | Trabajo previo de Diego | 2026-05-26 | Limpieza y modelos de regresion; que reutilizar y que no aplica |
| M01 | `methodology/metodologia-kdd.md` | Metodologia KDD para el proyecto | 2026-05-26 | Fases, algoritmos candidatos, metricas de evaluacion |

## Entregables del proyecto

Los entregables se escriben como archivos `.md` en `docs/entregables/` y se renderizan
a PDF al final del proyecto. Estado actual:

| Seccion | Archivo | Estado |
|---------|---------|--------|
| 1. Identificacion del universo | `docs/entregables/01-identificacion-universo.md` | Completado |
| 2. Seleccion de datos | `docs/entregables/02-seleccion-datos.md` | Completado |
| 3. Pre-procesamiento | `docs/entregables/03-preprocesamiento.md` | Pendiente |
| 4. Transformacion | `docs/entregables/04-transformacion.md` | Pendiente |
| 5. Modelo supervisado | `docs/entregables/05-modelo-supervisado.md` | Pendiente |
| 6. Modelo no supervisado | `docs/entregables/06-modelo-no-supervisado.md` | Pendiente |
| 7. Conclusiones | `docs/entregables/07-conclusiones.md` | Pendiente |

---

## Como agregar documentos

1. Crear archivo en la subcarpeta correspondiente con frontmatter YAML
2. **Actualizar este INDEX.md** con una nueva fila en la tabla
3. Usar formato: `| ID | ruta | titulo | fecha | descripcion |`
