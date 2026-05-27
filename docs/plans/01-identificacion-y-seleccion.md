---
title: Subplan 01 — Identificacion del universo y seleccion de datos
date: 2026-05-26
status: completado
---

# Subplan 01 — Identificacion del universo y seleccion de datos

## Estado: COMPLETADO

## Punto 1: Identificacion del universo

- [x] Cargar `viviendas.csv` (90,324 registros, 82 columnas)
- [x] Elegir entidad federativa: **Nuevo Leon (19)** — 3,767 registros
- [x] Elegir variable etiqueta: **`est_socio`** (4 clases)
- [x] Establecer hipotesis (prediccion >70% + clusters por infraestructura)
- [x] Generar matriz de correlacion (3 figuras en `results/figures/`)
- [x] Seleccionar 5 atributos: `mat_pisos`, `focos`, `drenaje`, `agua_ent`, `num_cuarto`

## Punto 2: Seleccion de datos

- [x] Decidir: trabajar con el total de 3,767 registros (sin submuestreo)
- [x] Filtrar dataset y guardar en `data/processed/viviendas_nuevo_leon.csv`
- [x] Verificar nulos: solo `focos` con 13 nulos (0.3%), resto completo

## Artefactos generados

- `data/processed/viviendas_nuevo_leon.csv` — dataset de trabajo (3,767 x 8)
- `results/figures/01-matriz-correlacion-completa.png`
- `results/figures/02-correlacion-est-socio.png`
- `results/figures/03-correlacion-atributos-seleccionados.png`
- `docs/entregables/01-identificacion-universo.md` — entregable punto 1
- `docs/entregables/02-seleccion-datos.md` — entregable punto 2
