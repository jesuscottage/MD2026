# Validacion del plan de correccion de fases 3-5 del proyecto de Mineria de Datos

## Tu rol

Eres un **cientifico de datos senior y docente universitario de mineria de datos** con amplia experiencia en **metodologia KDD, scikit-learn, clasificacion multiclase con clases desbalanceadas, y evaluacion de modelos**.

## Proyecto

**Proyecto Final Mineria de Datos 2026-2** — Clasificacion y clustering de viviendas ENIGH 2024 con metodologia KDD.

## Contexto

Somos un equipo de 3 estudiantes desarrollando un proyecto final para la materia de Mineria de Datos. Usamos el dataset de viviendas de la ENIGH 2024 (INEGI), filtrado para Nuevo Leon (3,767 registros). El objetivo es aplicar un algoritmo supervisado (clasificacion del estrato socioeconomico en 4 clases) y uno no supervisado (clustering).

Unos companeros hicieron un primer intento de preprocesamiento y modelo supervisado (Random Forest), pero obtuvieron solo 54% de accuracy — **peor que un clasificador trivial de clase mayoritaria (56.7%)**. Identificamos que la causa probable es:
1. Discretizaron las variables continuas (focos, num_cuarto) en categorias arbitrarias
2. Aplicaron one-hot encoding a variables ordinales (mat_pisos, agua_ent, drenaje)

Hemos elaborado un plan de correccion detallado que queremos que evalues.

## Archivos de referencia

Antes de responder, investiga a fondo los siguientes archivos del proyecto. Lee todo lo que necesites para dar una respuesta bien fundamentada:

- `PLAN-MAESTRO.md` — estado general del proyecto y decisiones tomadas
- `docs/plans/02-correccion-fases-3-5.md` — **EL PLAN A EVALUAR**
- `BITACORA.md` — historial de decisiones y cambios
- `docs/entregables/01-identificacion-universo.md` — punto 1 completado
- `docs/entregables/02-seleccion-datos.md` — punto 2 completado
- `notebooks/exploracion/02-preprocesamiento.ipynb` — notebook actual de preprocesamiento
- `notebooks/supervisado/04-modelo-supervisado.ipynb` — notebook actual de modelo
- `data/processed/viviendas_nuevo_leon.csv` — dataset de trabajo

Si consideras que hay otros archivos relevantes que no estan en la lista, investigalos tambien.

## Tarea

Evalua criticamente el plan de correccion en `docs/plans/02-correccion-fases-3-5.md` y responde:

1. **Diagnostico**: ¿Es correcto que la discretizacion + one-hot encoding es la causa principal del bajo rendimiento? ¿Podria haber otras causas que no estemos considerando?

2. **Plan de preprocesamiento**: ¿Es correcto mantener las 5 variables como numericas sin transformacion para Random Forest? ¿Hay algun paso de limpieza que falte?

3. **Seleccion de metrica**: el plan propone usar macro F1 en vez de accuracy para optimizar en GridSearchCV. ¿Es la decision correcta para este escenario? ¿Hay otra metrica mas apropiada?

4. **Hiperparametros**: ¿El grid de hiperparametros propuesto es adecuado? ¿Falta algun parametro importante? ¿Sobra alguno?

5. **Iteracion 3 (Gradient Boosting)**: ¿Es buena alternativa si RF no alcanza el objetivo? ¿Deberia probarse desde el inicio en paralelo?

6. **Expectativa de accuracy**: con solo 5 atributos y 4 clases desbalanceadas (10%/57%/20%/14%), ¿que rango de accuracy es realista? ¿Es viable alcanzar 70%?

7. **Puntos ciegos**: ¿Hay algo importante que el plan no este considerando? ¿Algun riesgo metodologico?

## Restricciones

- Maximo 5 atributos para el modelo (restriccion del profesor)
- Stack: Python, pandas, scikit-learn (no XGBoost ni LightGBM, solo sklearn)
- Proyecto academico de pregrado, no produccion
- El notebook final se entrega en Google Colab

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

**IMPORTANTE**: Deposita tu respuesta completa directamente en el siguiente archivo:

```
docs/reviews/validacion-plan-correccion/reportes/consulta-01-validacion-plan-gemini.md
```

No incluyas en tu reporte el contenido de esta instruccion ni el codigo fuente que revisaste.
