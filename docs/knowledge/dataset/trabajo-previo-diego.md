---
title: Trabajo previo de Diego — InmoPredict / ValoraCasa
date: 2026-05-26
category: dataset
tags: [referencia, Diego, limpieza, modelos, regresion]
status: complete
---

# Trabajo previo de Diego (Analisis de Datos)

## Contexto

Diego realizo un proyecto llamado "InmoPredict / ValoraCasa" para la materia de
Analisis de Datos en la Toma de Decisiones, utilizando el mismo dataset `viviendas.csv`
de la ENIGH 2024. Su objetivo era estimar el valor de renta de las viviendas.

**Ubicacion**: `references/diego-limpieza.ipynb` y `references/diego-modelos.ipynb`

## Que hizo Diego

### 1. Limpieza de datos (`diego-limpieza.ipynb`)

- Selecciono 50 de 82 variables relevantes para su modelo
- Convirtio todas las columnas a formato numerico (Int64)
- Trato valores nulos segun la logica del cuestionario:
  - `renta`: nulos → 0 (viviendas no rentadas, tenencia != 1)
  - `tipo_viv`, `mat_pisos`: nulos → 0 (no especificado)
  - `antigua_ne` → creo variable bandera `antiguedad_no_especificada` (0/1)
  - `antiguedad`: nulos → -1 (codigo interno)
  - `ab_agua`, `dotac_agua`: nulos → 0 (no tienen agua entubada, agua_ent=3)
  - `uso_compar`, `sanit_agua`, `bano_*`: nulos → 0 (no tienen excusado, excusado=3)
  - `focos`, `combus`: nulos → 0 (no especificado)
- No encontro registros duplicados (0 duplicados exactos, 0 por folioviv)
- Exporto `viviendas_limpio_inmopredict.csv`

### 2. Modelos entrenados (`diego-modelos.ipynb`)

- **Variable objetivo**: `log_renta` (log(renta + 1), transformacion logaritmica)
- **Filtro**: solo viviendas con renta > 0 (11,566 de 90,324)
- **Outliers**: elimino rentas sobre el percentil 99
- **Registros finales**: ~11,455

#### Preprocesamiento de variables

- Variables binarias (1=Si, 2=No) → convertidas a (1=Si, 0=No)
- Variables de problemas (1=Si, 2=No, 9=No sabe) → (1=Si, 0=No/No sabe)
- `ubica_geo` → convertida a `renta_media_municipio` (feature engineering)

#### Variables clasificadas por tipo

| Tipo | Variables | Cantidad |
|------|-----------|----------|
| Ordinales | tam_loc, est_socio, dotac_agua, focos, num_cuarto, cuart_dorm, antiguedad, bano_comp, bano_excus, bano_regad | 10 |
| Nominales | tipo_viv, mat_pared, mat_techos, mat_pisos, lugar_coc, agua_ent, ab_agua, sanit_agua, excusado, uso_compar, drenaje, disp_elect, combus, eli_basura | 14 |
| Binarias | cocina, lavadero, fregadero, regadera, tinaco_azo, cisterna, pileta, calent_sol, calent_gas, medid_luz, bomba_agua, tanque_gas, aire_acond, calefacc, p_grietas, p_pandeos, p_levanta, p_humedad, p_fractura, p_electric, p_tuberias, antiguedad_no_especificada | 22 |
| Geografica | renta_media_municipio | 1 |

#### Modelos y resultados

| Modelo | R² CV Media | R² Test | RMSE Test |
|--------|-------------|---------|-----------|
| Regresion Lineal | 0.6106 | 0.6163 | 0.4075 |
| Random Forest | 0.6499 | 0.6569 | 0.3854 |
| **XGBoost** | **0.6662** | **0.6753** | **0.3749** |

- Division: 80% train / 20% test, estratificado por `est_socio`
- Validacion cruzada: 5 pliegues (KFold)
- Mejor modelo: XGBoost

## Que nos sirve para nuestro proyecto

### Directamente reutilizable

1. **Tratamiento de nulos**: la logica de por que son nulos (segun flujo del cuestionario)
2. **Conversion de tipos**: el proceso de convertir a numerico
3. **Clasificacion de variables**: ordinales vs nominales vs binarias
4. **Recodificacion binaria**: convertir 1/2 → 1/0
5. **Manejo de problemas estructurales**: convertir 9 → 0

### No aplica directamente

1. **Modelos de regresion**: Diego predice `renta` (variable continua).
   Nosotros necesitamos **clasificacion** (supervisado) y **clustering** (no supervisado)
2. **Variable `renta_media_municipio`**: es feature engineering especifico para regresion
3. **Transformacion logaritmica**: solo aplica a variables continuas de respuesta
4. **Filtro de renta > 0**: nosotros trabajamos con todas las viviendas (o un subconjunto
   filtrado por entidad federativa)

### Diferencias clave con nuestro proyecto

| Aspecto | Diego | Nosotros |
|---------|-------|----------|
| Objetivo | Predecir renta (regresion) | Clasificacion + clustering |
| Filtro | renta > 0 (11,455 registros) | Por entidad federativa |
| Variable objetivo | log_renta (continua) | Etiqueta categorica (a definir) |
| Algoritmo supervisado | Regresion Lineal, RF, XGBoost | Clasificacion (a elegir) |
| Algoritmo no supervisado | No aplico | Clustering (a elegir) |
| Metricas | R², RMSE, MAE | Accuracy, Precision, Recall, F1, ROC, Silueta |
| Atributos | 47 variables | Maximo 5 atributos |
