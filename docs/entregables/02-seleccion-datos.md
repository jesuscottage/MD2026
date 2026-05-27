# 2. Seleccion de los datos sobre los que se trabajara

## 2a. Determinacion del conjunto de trabajo

Se determino trabajar con el **total de registros** de la entidad federativa de Nuevo Leon,
sin necesidad de tomar una muestra adicional.

### Registros resultantes

| Concepto | Cantidad |
|----------|----------|
| Dataset original (nacional) | 90,324 |
| Filtro por Nuevo Leon (ubica_geo empieza con "19") | 3,767 |
| **Registros de trabajo** | **3,767** |

### Justificacion de usar el total

1. **Tamano manejable**: 3,767 registros es un volumen que cualquier algoritmo de machine
   learning puede procesar sin problemas de rendimiento, tanto en Google Colab como localmente
2. **No se pierde informacion**: al usar el total se evita el error de muestreo y se
   aprovecha toda la variabilidad disponible en los datos
3. **Representatividad**: el diseño muestral de la ENIGH ya garantiza representatividad
   a nivel estatal; reducir mas la muestra comprometeria esa representatividad
4. **Clases minoritarias**: la clase "bajo" tiene solo 368 registros (9.8%) y la clase
   "alto" tiene 519 (13.8%). Un submuestreo reduciria aun mas estas clases, dificultando
   la clasificacion

### Atributos seleccionados

El dataset de trabajo contiene 8 columnas:

| Columna | Rol | Descripcion |
|---------|-----|-------------|
| `folioviv` | Identificador | Clave unica de la vivienda |
| `ubica_geo` | Contexto | Ubicacion geografica (entidad + municipio) |
| `est_socio` | **Etiqueta** | Estrato socioeconomico (1-4) |
| `mat_pisos` | Atributo 1 | Material predominante del piso |
| `num_cuarto` | Atributo 2 | Numero total de cuartos |
| `agua_ent` | Atributo 3 | Ubicacion del agua entubada |
| `drenaje` | Atributo 4 | Destino del drenaje |
| `focos` | Atributo 5 | Total de focos en la vivienda |

### Valores nulos en el dataset filtrado

| Variable | Nulos | Porcentaje | Tratamiento previsto |
|----------|-------|------------|---------------------|
| `focos` | 13 | 0.3% | Se tratara en la fase de pre-procesamiento |
| Resto | 0 | 0% | Sin valores faltantes |

El dataset filtrado se guardo en `data/processed/viviendas_nuevo_leon.csv`.
