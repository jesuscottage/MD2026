---
title: Metodologia KDD para el proyecto
date: 2026-05-26
category: methodology
tags: [KDD, mineria-de-datos, metodologia, supervisado, no-supervisado]
status: complete
---

# Metodologia KDD — Aplicada al proyecto

## Fases KDD segun el proyecto

### Fase 1: Identificacion del universo de datos

1. Utilizar `data/raw/viviendas.csv`
2. Filtrar por una entidad federativa usando `ubica_geo` (primeros 2 digitos)
3. Elegir la etiqueta categorica para el supervisado (o crear una derivada)
4. Establecer hipotesis sobre el analisis
5. Generar matriz de correlacion
6. Seleccionar <= 5 atributos (guiado por la correlacion)

### Fase 2: Seleccion de datos

- Determinar si se usa el total de registros del estado o una muestra
- Si se elige muestra, debe ser estadisticamente significativa

### Fase 3: Pre-procesamiento y limpieza

- Validar datos completos en los atributos seleccionados
- Corregir errores de acentos/codificacion
- Discretizar atributos si se requiere (y justificar la razon)

### Fase 4: Transformacion

- Particionar en conjunto de entrenamiento y pruebas

### Fase 5: Modelo supervisado (clasificacion)

Requisitos del proyecto:
- [ ] Justificar la eleccion del algoritmo
- [ ] Ejecutar entrenamiento, pruebas (y opcionalmente validacion)
- [ ] Construir la **matriz de confusion**
- [ ] Calcular metricas:
  - [ ] Accuracy
  - [ ] Precision
  - [ ] Recall
  - [ ] F1-Score
  - [ ] Curva ROC
- [ ] Ajustar hiperparametros e iterar
- [ ] Explicar resultados: presentacion, interpretacion, hipotesis, conclusiones

### Fase 6: Modelo no supervisado (clustering)

Requisitos del proyecto:
- [ ] Justificar la eleccion del algoritmo
- [ ] Usar **metodo del codo** para elegir numero de clusters
- [ ] Ejecutar el algoritmo
- [ ] Iterar hasta resultado satisfactorio
- [ ] Usar **metrica de Silueta** para validar
- [ ] Explicar resultados: presentacion, interpretacion, hipotesis, conclusiones

### Fase 7: Conclusiones

- Conclusiones individuales (cada integrante)
- Conclusiones de grupo

## Algoritmos candidatos

### Supervisados (clasificacion)

| Algoritmo | Pros | Contras | Ideal para |
|-----------|------|---------|------------|
| Arbol de Decision | Interpretable, visual | Overfitting | Variables categoricas |
| Random Forest | Robusto, buena precision | Menos interpretable | Datasets medianos |
| KNN | Simple, sin entrenamiento | Lento en prediccion | Pocas dimensiones |
| SVM | Bueno con pocas features | Dificil interpretar | Separacion clara |
| Naive Bayes | Rapido, simple | Asume independencia | Clasificacion binaria |
| Regresion Logistica | Interpretable, probabilidades | Solo lineal | Clasificacion binaria |

### No supervisados (clustering)

| Algoritmo | Pros | Contras | Ideal para |
|-----------|------|---------|------------|
| K-Means | Rapido, escalable | Requiere K, sensible a outliers | Clusters esfericos |
| DBSCAN | Detecta outliers, no requiere K | Sensible a parametros | Formas arbitrarias |
| Jerarquico | Dendrograma visual | Lento con muchos datos | Exploracion |

## Metricas de evaluacion

### Supervisado

- **Accuracy**: (TP+TN) / Total — rendimiento general
- **Precision**: TP / (TP+FP) — de los que predije positivos, cuantos lo eran
- **Recall**: TP / (TP+FN) — de los positivos reales, cuantos detecte
- **F1-Score**: 2*(P*R)/(P+R) — balance entre precision y recall
- **Curva ROC / AUC**: capacidad discriminatoria del modelo

### No supervisado

- **Metodo del codo**: grafica de inercia vs K para elegir el numero optimo de clusters
- **Coeficiente de Silueta**: mide que tan bien asignado esta cada punto (-1 a 1, mayor es mejor)
