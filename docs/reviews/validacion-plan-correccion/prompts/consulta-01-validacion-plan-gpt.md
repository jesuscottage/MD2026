# Validacion del plan de correccion de fases 3-5 del proyecto de Mineria de Datos

## Tu rol

Eres un **cientifico de datos senior y docente universitario de mineria de datos** con amplia experiencia en **metodologia KDD, scikit-learn, clasificacion multiclase con clases desbalanceadas, y evaluacion de modelos**.

## Proyecto

**Proyecto Final Mineria de Datos 2026-2** — Clasificacion y clustering de viviendas ENIGH 2024 con metodologia KDD.

## Contexto

Somos un equipo de 3 estudiantes desarrollando un proyecto final para la materia de Mineria de Datos. Usamos el dataset de viviendas de la ENIGH 2024 (INEGI), filtrado para el estado de Nuevo Leon (3,767 registros, reducidos a 3,754 tras eliminar nulos). El objetivo es aplicar un algoritmo supervisado (clasificacion del estrato socioeconomico en 4 clases) y uno no supervisado (clustering).

Unos companeros hicieron un primer intento de preprocesamiento y modelo supervisado (Random Forest), pero obtuvieron solo 54% de accuracy — **peor que un clasificador trivial de clase mayoritaria (56.7%)**. Identificamos que la causa probable es:
1. Discretizaron las variables continuas (focos, num_cuarto) en categorias arbitrarias
2. Aplicaron one-hot encoding a variables ordinales (mat_pisos, agua_ent, drenaje)

Hemos elaborado un plan de correccion que queremos que evalues.

## Informacion del proyecto relevante

### Dataset

- **Fuente**: ENIGH 2024 (INEGI), tabla viviendas
- **Registros**: 3,754 (tras filtrar Nuevo Leon y eliminar 13 nulos de focos)
- **Variable objetivo**: `est_socio` (estrato socioeconomico, 4 clases):
  - Clase 1 (Bajo): 368 registros (9.8%)
  - Clase 2 (Medio bajo): 2,136 registros (56.7%)
  - Clase 3 (Medio alto): 744 registros (19.8%)
  - Clase 4 (Alto): 519 registros (13.8%)

### 5 atributos seleccionados (restriccion del profesor: maximo 5)

| Variable | Tipo | Valores | Correlacion con est_socio |
|----------|------|---------|--------------------------|
| `mat_pisos` | Ordinal | 1 (tierra), 2 (cemento), 3 (madera/mosaico) | +0.5161 |
| `focos` | Numerico continuo | Enteros positivos (1-50+) | +0.4881 |
| `drenaje` | Ordinal | 1 (red publica), 2 (fosa), 3 (barranca), 4 (rio), 5 (no tiene) | -0.4947 |
| `agua_ent` | Ordinal | 1 (dentro), 2 (patio), 3 (no tiene) | -0.4034 |
| `num_cuarto` | Numerico continuo | Enteros positivos (1-15+) | +0.3200 |

### Correlacion entre los 5 atributos

|  | mat_pisos | num_cuarto | agua_ent | drenaje | focos |
|--|-----------|------------|----------|---------|-------|
| mat_pisos | 1.000 | +0.332 | -0.327 | -0.407 | +0.410 |
| num_cuarto | +0.332 | 1.000 | -0.198 | -0.193 | +0.553 |
| agua_ent | -0.327 | -0.198 | 1.000 | +0.596 | -0.259 |
| drenaje | -0.407 | -0.193 | +0.596 | 1.000 | -0.289 |
| focos | +0.410 | +0.553 | -0.259 | -0.289 | 1.000 |

### Lo que hicieron los companeros (problematico)

**Notebook de preprocesamiento:**
```python
# Discretizaron focos en 3 categorias
binsFocos = [0, 4, 9, float('inf')]
labelsFocos = ['bajo', 'medio', 'alto']
datasetLimpio['focos_cat'] = pd.cut(datasetLimpio['focos'], bins=binsFocos, labels=labelsFocos)

# Discretizaron num_cuarto en 3 categorias
binsCuartos = [0, 2, 4, float('inf')]
labelsCuartos = ['pequena', 'mediana', 'grande']
datasetLimpio['num_cuarto_cat'] = pd.cut(datasetLimpio['num_cuarto'], bins=binsCuartos, labels=labelsCuartos)

# Eliminaron las columnas originales
datasetLimpio = datasetLimpio.drop(columns=['focos', 'num_cuarto'])
```

**Notebook de transformacion/modelo:**
```python
# Aplicaron one-hot encoding a TODAS las variables
columnas = ['mat_pisos', 'agua_ent', 'drenaje', 'focos_cat', 'num_cuarto_cat']
datasetEncoded = pd.get_dummies(dataset, columns=columnas, drop_first=True)

# Random Forest
randomForestModel = RandomForestClassifier(n_estimators=100, max_depth=10,
                                            class_weight='balanced', random_state=42)
# GridSearchCV
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [10, 15, None],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}
grid_search = GridSearchCV(estimator=rf_base, param_grid=param_grid,
                           cv=5, n_jobs=-1, scoring='accuracy')
```

**Resultado**: 53% accuracy (base), 54% accuracy (optimizado). Peor que baseline trivial (56.7%).

### Plan de correccion propuesto

**Paso 1 — Preprocesamiento corregido:**
- Mantener `focos` y `num_cuarto` como variables numericas (NO discretizar)
- Mantener `mat_pisos`, `agua_ent`, `drenaje` como numericas (NO one-hot encoding)
- Eliminar 13 nulos de `focos` con dropna
- Verificar rangos validos y outliers
- EDA post-limpieza con boxplots por estrato

**Paso 2 — Transformacion + Modelo:**
- NO aplicar one-hot encoding (RF maneja ordinales nativamente)
- Train/test split 80/20 estratificado
- Establecer baseline trivial (56.7%)
- Iteracion 1: RF base con class_weight='balanced'
- Iteracion 2: GridSearchCV con:
  ```python
  param_grid = {
      'n_estimators': [100, 200, 500],
      'max_depth': [5, 10, 15, None],
      'min_samples_split': [2, 5, 10],
      'min_samples_leaf': [1, 2, 4],
      'class_weight': ['balanced', 'balanced_subsample']
  }
  GridSearchCV(..., cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
               scoring='f1_macro')
  ```
- Iteracion 3 (condicional): GradientBoostingClassifier si macro F1 < 0.60
- Feature importance y analisis de errores
- Metricas: accuracy, precision, recall, F1 (por clase, macro, weighted), confusion matrix, ROC

**Criterios de exito:**
- Superar baseline trivial significativamente
- Macro F1 >= 0.55 (ideal >= 0.65)
- Accuracy >= 60% (ideal >= 70%)

## Tarea

Evalua criticamente el plan de correccion y responde:

1. **Diagnostico**: ¿Es correcto que la discretizacion + one-hot encoding es la causa principal del bajo rendimiento? ¿Podria haber otras causas?

2. **Plan de preprocesamiento**: ¿Es correcto mantener las 5 variables como numericas sin transformacion para Random Forest? ¿Hay algun paso de limpieza que falte?

3. **Seleccion de metrica**: ¿Es correcto usar macro F1 como metrica principal para optimizar? ¿Hay otra metrica mas apropiada?

4. **Hiperparametros**: ¿El grid propuesto es adecuado? ¿Falta o sobra algo?

5. **Gradient Boosting como plan B**: ¿Es buena alternativa? ¿Deberia probarse desde el inicio?

6. **Expectativa de accuracy**: con 5 atributos y 4 clases desbalanceadas, ¿que rango es realista? ¿Es viable 70%?

7. **Puntos ciegos**: ¿Hay algo importante que el plan no considere? ¿Algun riesgo metodologico?

## Restricciones

- Maximo 5 atributos (restriccion del profesor)
- Stack: Python, pandas, scikit-learn (no XGBoost ni LightGBM)
- Proyecto academico de pregrado
- Notebook final en Google Colab

## Formato de respuesta

```
### 1. Evaluacion del diagnostico
### 2. Evaluacion del preprocesamiento
### 3. Evaluacion de la metrica
### 4. Evaluacion de hiperparametros
### 5. Evaluacion de Gradient Boosting como plan B
### 6. Expectativa realista de rendimiento
### 7. Puntos ciegos y riesgos
### 8. Recomendaciones concretas (tabla: prioridad, accion, justificacion)
### 9. Veredicto final (1-2 parrafos)
```

## Instruccion de output

Proporciona tu reporte completo directamente en tu respuesta, formateado en Markdown.
El usuario lo copiara al archivo correspondiente del proyecto.
