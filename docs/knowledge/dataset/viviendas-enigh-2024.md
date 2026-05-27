---
title: Dataset viviendas.csv — ENIGH 2024
date: 2026-05-26
category: dataset
tags: [ENIGH, INEGI, viviendas, datos, variables]
status: complete
---

# Dataset viviendas.csv — ENIGH 2024

## Informacion general

| Campo | Valor |
|-------|-------|
| Fuente | INEGI — Encuesta Nacional de Ingresos y Gastos de los Hogares 2024 |
| Archivo | `data/raw/viviendas.csv` |
| Registros | 90,324 |
| Columnas | 82 |
| Formato | CSV |
| Tabla | VIVIENDAS (seccion I del Cuestionario de Hogares y Vivienda) |

## Contenido

La tabla VIVIENDAS contiene las caracteristicas de las viviendas captadas en la seccion I
del cuestionario: recuento de residentes y hogares, ubicacion geografica, diseno muestral
y factor de expansion.

## Variables clave para el proyecto

### Identificacion y filtro

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `folioviv` | Identificador unico de la vivienda | C(10) | Compuesto: 2 digitos entidad + ambito + UPM + consecutivo |
| `ubica_geo` | Ubicacion geografica (entidad + municipio) | C(5) | Primeros 2 digitos = entidad federativa |
| `tam_loc` | Tamano de localidad | C(1) | 1=100k+, 2=15k-99k, 3=2.5k-14.9k, 4=<2.5k |
| `est_socio` | Estrato socioeconomico | C(1) | 1=bajo, 2=medio bajo, 3=medio alto, 4=alto |
| `factor` | Factor de expansion | N(5) | Para inferencia poblacional |

### Caracteristicas fisicas de la vivienda

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `tipo_viv` | Clase de vivienda | C(1) | 1=Casa unica, 2=Comparte terreno, 3=Duplex, 4=Depto, 5=Vecindad, 6=Cuarto azotea, 7=Local no construido |
| `mat_pared` | Material de paredes | C(1) | 1=Desecho..8=Tabique/ladrillo/block |
| `mat_techos` | Material de techos | C(2) | 01=Desecho..10=Losa concreto |
| `mat_pisos` | Material de pisos | C(1) | 1=Tierra, 2=Cemento, 3=Madera/mosaico |
| `antiguedad` | Antiguedad en anos | N(2) | 0-99 |
| `num_cuarto` | Numero total de cuartos | N(2) | — |
| `cuart_dorm` | Cuartos dormitorio | N(2) | — |
| `cocina` | Tiene cocina | C(1) | 1=Si, 2=No |

### Servicios basicos

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `agua_ent` | Agua entubada | C(1) | 1=Dentro, 2=Patio, 3=No tiene |
| `ab_agua` | Abastecimiento de agua | C(1) | 1=Servicio publico..7=Otro lugar |
| `dotac_agua` | Dotacion de agua | C(1) | 1=Diario..5=De vez en cuando |
| `excusado` | Instalacion sanitaria | C(1) | 1=Excusado, 2=Letrina, 3=No tiene |
| `drenaje` | Destino de drenaje | C(1) | 1=Red publica..5=No tiene |
| `disp_elect` | Disponibilidad electrica | C(1) | 1=Servicio publico..5=No tiene |
| `eli_basura` | Eliminacion de basura | C(1) | 1=Camion..8=Rio/lago |
| `combus` | Combustible para cocinar | C(1) | 1=Lena..7=No cocinan |

### Amenidades y equipamiento

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `lavadero` | Tiene lavadero | C(1) | 1=Si, 2=No |
| `fregadero` | Tiene fregadero | C(1) | 1=Si, 2=No |
| `regadera` | Tiene regadera | C(1) | 1=Si, 2=No |
| `tinaco_azo` | Tiene tinaco | C(1) | 1=Si, 2=No |
| `cisterna` | Tiene cisterna | C(1) | 1=Si, 2=No |
| `calent_sol` | Calentador solar | C(1) | 1=Si, 2=No |
| `calent_gas` | Calentador gas | C(1) | 1=Si, 2=No |
| `aire_acond` | Aire acondicionado | C(1) | 1=Si, 2=No |
| `calefacc` | Calefaccion | C(1) | 1=Si, 2=No |
| `medid_luz` | Medidor de luz | C(1) | 1=Si, 2=No |
| `tanque_gas` | Tanque gas estacionario | C(1) | 1=Si, 2=No |

### Tenencia y renta

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `tenencia` | Tipo de tenencia | C(1) | 1=Rentada, 2=Prestada, 3=Propia pagando, 4=Propia, 5=Intestada, 6=Otra |
| `renta` | Monto renta mensual | N(6) | Solo si tenencia=1 |
| `estim_pago` | Estimacion del alquiler | N(9) | Valor estimado si la estuviera rentando |

### Problemas estructurales

| Variable | Descripcion | Tipo | Valores |
|----------|-------------|------|---------|
| `p_grietas` | Grietas en techos/muros | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_pandeos` | Pandeos en puertas/ventanas | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_levanta` | Levantamientos de piso | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_humedad` | Filtraciones/humedad | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_fractura` | Fracturas en muros | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_electric` | Problemas electricos | C(1) | 1=Si, 2=No, 9=No sabe |
| `p_tuberias` | Problemas de tuberias | C(1) | 1=Si, 2=No, 9=No sabe |

### Residentes

| Variable | Descripcion | Tipo |
|----------|-------------|------|
| `tot_resid` | Total de residentes | N(2) |
| `tot_hom` | Total de hombres | N(2) |
| `tot_muj` | Total de mujeres | N(2) |
| `tot_hog` | Total de hogares | N(2) |

## Codificacion de ubica_geo por entidad federativa

Los primeros 2 digitos del campo `ubica_geo` identifican la entidad:

| Clave | Entidad | Clave | Entidad |
|-------|---------|-------|---------|
| 01 | Aguascalientes | 17 | Morelos |
| 02 | Baja California | 18 | Nayarit |
| 03 | Baja California Sur | 19 | Nuevo Leon |
| 04 | Campeche | 20 | Oaxaca |
| 05 | Coahuila | 21 | Puebla |
| 06 | Colima | 22 | Queretaro |
| 07 | Chiapas | 23 | Quintana Roo |
| 08 | Chihuahua | 24 | San Luis Potosi |
| 09 | Ciudad de Mexico | 25 | Sinaloa |
| 10 | Durango | 26 | Sonora |
| 11 | Guanajuato | 27 | Tabasco |
| 12 | Guerrero | 28 | Tamaulipas |
| 13 | Hidalgo | 29 | Tlaxcala |
| 14 | Jalisco | 30 | Veracruz |
| 15 | Estado de Mexico | 31 | Yucatan |
| 16 | Michoacan | 32 | Zacatecas |

## Notas sobre valores especiales

- El valor `&` en variables categoricas representa "no especificado"
- Muchas variables binarias usan 1=Si, 2=No (no 0/1)
- Variables de problemas estructurales: 9 = "No sabe"
- `renta` solo tiene valor cuando `tenencia` = 1 (rentada)
- `ab_agua` y `dotac_agua` son nulos cuando `agua_ent` = 3 (no tiene agua entubada)
- `uso_compar`, `sanit_agua`, `bano_*` son nulos cuando `excusado` = 3 (no tiene)
