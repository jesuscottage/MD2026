# 1. Identificacion del universo de datos

## 1a. Archivo de datos utilizado

Se utiliza el archivo `viviendas.csv` de la Encuesta Nacional de Ingresos y Gastos de los
Hogares (ENIGH) 2024, publicada por el Instituto Nacional de Estadistica y Geografia (INEGI).

- **Archivo**: `viviendas.csv`
- **Registros totales**: 90,324 viviendas a nivel nacional
- **Variables**: 82 columnas que describen caracteristicas fisicas, servicios, amenidades,
  tenencia, problemas estructurales y datos demograficos de las viviendas

## 1b. Entidad federativa seleccionada

Se filtro el dataset por la entidad federativa de **Nuevo Leon** (clave `19`) utilizando
los primeros dos digitos del campo `ubica_geo`.

**Justificacion de la eleccion**:
- Cuenta con **3,767 registros**, un tamano suficiente para entrenar y evaluar modelos
  de machine learning sin necesidad de muestreo adicional
- Presenta **buena diversidad en los 4 estratos socioeconomicos**: bajo (9.8%),
  medio bajo (56.7%), medio alto (19.8%) y alto (13.8%), lo cual favorece la clasificacion
- Tiene contrastes urbano-rurales interesantes para descubrir patrones en el clustering

Se descarto Veracruz (30, 2,951 registros) por desbalance severo en la variable objetivo:
85% de las viviendas se concentran en los estratos bajo y medio bajo, con apenas 2.8% en
estrato alto (83 registros), lo cual dificultaria la clasificacion.

## 1c. Variable etiqueta para el algoritmo supervisado

Se eligio **`est_socio`** (estrato socioeconomico) como variable etiqueta categorica.

| Valor | Etiqueta | Registros en NL | Porcentaje |
|-------|----------|-----------------|------------|
| 1 | Bajo | 368 | 9.8% |
| 2 | Medio bajo | 2,136 | 56.7% |
| 3 | Medio alto | 744 | 19.8% |
| 4 | Alto | 519 | 13.8% |

**Justificacion**: esta variable tiene 4 clases con distribucion razonable y permite
formular una pregunta de investigacion con sentido practico: *"¿Se puede predecir el
estrato socioeconomico de una vivienda a partir de sus caracteristicas fisicas y de servicios?"*

## 1d. Hipotesis

> "Las caracteristicas fisicas de la vivienda (materiales de construccion, numero de cuartos,
> servicios disponibles) permiten predecir el estrato socioeconomico con una precision superior
> al 70%. Ademas, las viviendas se agrupan naturalmente en clusters que reflejan niveles
> diferenciados de infraestructura y equipamiento."

Esta hipotesis cubre ambos algoritmos:
- **Supervisado**: la prediccion del estrato con >70% de accuracy
- **No supervisado**: la existencia de agrupaciones naturales por nivel de infraestructura

## 1e. Matriz de correlacion

Se genero la matriz de correlacion del dataset filtrado para Nuevo Leon, evaluando
la relacion de cada variable con la etiqueta `est_socio`.

### Correlacion con est_socio (top 15 por valor absoluto)

| Variable | Correlacion | Interpretacion |
|----------|-------------|----------------|
| `tam_loc` | -0.5934 | Localidades mas grandes → estratos mas altos |
| `combus` | +0.5199 | Combustibles mas basicos (lena) → estratos mas bajos |
| `mat_pisos` | +0.5161 | Mejor material de piso → estratos mas altos |
| `drenaje` | -0.4947 | Mejor drenaje (red publica) → estratos mas altos |
| `focos` | +0.4881 | Mas focos → estratos mas altos |
| `calent_gas` | -0.4799 | Tener calentador → estratos mas altos |
| `eli_basura` | -0.4693 | Recoleccion formal → estratos mas altos |
| `aire_acond` | -0.4572 | Tener A/C → estratos mas altos |
| `calefacc` | -0.4441 | Tener calefaccion → estratos mas altos |
| `agua_ent` | -0.4034 | Agua dentro de la vivienda → estratos mas altos |
| `regadera` | -0.3871 | Tener regadera → estratos mas altos |
| `lavadero` | -0.3783 | Tener lavadero → estratos mas altos |
| `fregadero` | -0.3734 | Tener fregadero → estratos mas altos |
| `excusado` | -0.3407 | Tener excusado → estratos mas altos |
| `num_cuarto` | +0.3200 | Mas cuartos → estratos mas altos |

*Nota: el signo de la correlacion depende de la codificacion de la variable en la ENIGH.
Por ejemplo, en variables binarias 1=Si, 2=No, una correlacion negativa con `est_socio`
indica que tener el servicio (valor 1) se asocia con estratos mas altos (valor mayor).*

### Figuras generadas

- `results/figures/01-matriz-correlacion-completa.png` — Heatmap de correlaciones entre
  16 variables relevantes
- `results/figures/02-correlacion-est-socio.png` — Grafica de barras de correlacion con
  `est_socio`, con los 5 atributos seleccionados resaltados en negritas
- `results/figures/03-correlacion-atributos-seleccionados.png` — Heatmap de correlacion
  entre los 5 atributos seleccionados y la etiqueta

## 1f. Subconjunto de atributos seleccionados

Se seleccionaron **5 atributos** que capturan diferentes dimensiones de las caracteristicas
de la vivienda, guiados por la matriz de correlacion:

| # | Variable | Correlacion con est_socio | Dimension que captura |
|---|----------|--------------------------|----------------------|
| 1 | `mat_pisos` | +0.5161 | Calidad de materiales de construccion |
| 2 | `focos` | +0.4881 | Tamano y equipamiento electrico |
| 3 | `drenaje` | -0.4947 | Infraestructura sanitaria |
| 4 | `agua_ent` | -0.4034 | Acceso a servicios basicos de agua |
| 5 | `num_cuarto` | +0.3200 | Tamano fisico de la vivienda |

**Justificacion de la seleccion**:
- Los 5 atributos tienen correlacion moderada a alta con `est_socio` (|r| entre 0.32 y 0.52)
- Cada uno captura una **dimension diferente**: materiales, tamano, agua, drenaje, electricidad
- La correlacion entre los atributos es moderada (maxima: agua_ent-drenaje = 0.596),
  lo que indica que aportan informacion complementaria sin ser completamente redundantes
- Se descartaron variables como `tam_loc` (correlacion -0.59) porque representa el contexto
  territorial, no una caracteristica fisica de la vivienda en si

### Correlacion entre los atributos seleccionados

|  | mat_pisos | num_cuarto | agua_ent | drenaje | focos |
|--|-----------|------------|----------|---------|-------|
| **mat_pisos** | 1.000 | +0.332 | -0.327 | -0.407 | +0.410 |
| **num_cuarto** | +0.332 | 1.000 | -0.198 | -0.193 | +0.553 |
| **agua_ent** | -0.327 | -0.198 | 1.000 | +0.596 | -0.259 |
| **drenaje** | -0.407 | -0.193 | +0.596 | 1.000 | -0.289 |
| **focos** | +0.410 | +0.553 | -0.259 | -0.289 | 1.000 |

La correlacion mas alta entre pares es `agua_ent`-`drenaje` (0.596), lo cual es esperado
ya que ambas son infraestructura hidrica, pero capturan aspectos diferentes: la fuente del
agua vs. el destino del drenaje.
