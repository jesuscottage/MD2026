# Validación del plan de clustering (Fase 6) — Proyecto Minería de Datos

## Tu rol

Eres un **científico de datos senior** con amplia experiencia en **clustering, metodología KDD
y proyectos académicos de minería de datos**.

## Proyecto

**Proyecto Final Minería de Datos 2026-2** — Clasificación y clustering de viviendas ENIGH 2024
con metodología KDD. Materia: Minería de Datos, Profesor: Ing. Héctor Bautista Vázquez.

## Contexto

El proyecto analiza la encuesta de viviendas ENIGH 2024 del INEGI para Nuevo León:
- **3,750 registros** (después de limpieza: 3,767 − 13 nulos − 4 outliers)
- **5 atributos**: `mat_pisos` (ordinal 1-3), `num_cuarto` (numérico), `agua_ent` (ordinal 1-3),
  `drenaje` (ordinal 1-5), `focos` (numérico)
- **Variable etiqueta** (solo para supervisado): `est_socio` (4 clases: bajo, medio bajo, medio alto, alto)
- **Restricción del profesor**: máximo 5 atributos en los modelos

Las fases 1-5 están completadas. El modelo supervisado (Gradient Boosting) alcanzó 65.1% accuracy,
confirmando la hipótesis de predicción >65%.

Ahora se diseña la **Fase 6: modelo no supervisado (clustering)**. La segunda hipótesis es:
"las viviendas se agrupan naturalmente en clusters que reflejan niveles diferenciados de
infraestructura y equipamiento".

## Archivos de referencia

Antes de responder, investiga a fondo los siguientes archivos del proyecto:

- `docs/plans/05-no-supervisado.md` — el plan completo a revisar
- `BITACORA.md` — historial de decisiones (ver Sesión 4 para las decisiones de esta fase)
- `PLAN-MAESTRO.md` — estado general del proyecto y resultados del supervisado

Si consideras que hay otros archivos relevantes, investígalos también.

## Tarea

Revisa el plan de clustering (`docs/plans/05-no-supervisado.md`) como revisor metodológico.
Evalúa específicamente los siguientes aspectos:

1. **Corrección técnica**: ¿El pipeline (StandardScaler → K-Means → codo → silueta) es el
   correcto para este dataset? ¿Hay algún paso omitido o incorrecto?
2. **Elección de K-Means**: ¿Es la mejor opción dado el contexto (dataset, requisitos del
   profesor, nivel académico)? ¿DBSCAN o jerárquico aportarían algo que K-Means no puede?
3. **StandardScaler**: ¿La justificación es correcta y completa?
4. **Rango de K (2 a 10)**: ¿Es apropiado? ¿Hay riesgo de elegir un K incorrecto?
5. **PCA para visualización**: ¿Es la técnica correcta? ¿Hay alternativas más apropiadas
   para este dataset con 5 variables?
6. **Métricas de evaluación** (silueta, ARI/pureza): ¿Son las correctas? ¿Se omite alguna
   que el profesor probablemente espere?
7. **Evaluación de hipótesis**: ¿La comparación clusters vs est_socio es metodológicamente
   correcta para un análisis no supervisado?
8. **Criterios de éxito**: ¿Los umbrales propuestos (silueta ≥ 0.30, ARI ≥ 0.20) son
   realistas para este tipo de datos?
9. **Puntos ciegos**: ¿Hay algo que el plan no contempla que podría ser un problema?

## Restricciones

- **Nivel académico**: es un proyecto estudiantil de pregrado. No sobreingeniería.
- **Máximo 5 atributos**: no se pueden añadir más variables ni hacer feature engineering.
- **Formato de entrega**: notebook de Google Colab con evidencias de ejecución.
- **Requisitos explícitos del profesor**: justificación del algoritmo, método del codo,
  métrica de silueta, iteraciones, explicación de resultados, evaluación de hipótesis.
- **Tiempo**: el proyecto debe entregarse pronto. No incluir experimentos opcionales.

## Formato de respuesta

Usa este formato estructurado:

```
### 1. Evaluación general del plan
[2-3 líneas sobre la solidez general del enfoque]

### 2. Tabla de revisión por aspecto

| Aspecto | Evaluación | Riesgo | Sugerencia |
|---------|-----------|--------|------------|
| Elección de algoritmo | ✓/⚠/✗ | Alto/Medio/Bajo/Ninguno | [texto] |
| StandardScaler | ... | ... | ... |
| Rango de K | ... | ... | ... |
| PCA | ... | ... | ... |
| Métricas | ... | ... | ... |
| Evaluación de hipótesis | ... | ... | ... |
| Criterios de éxito | ... | ... | ... |

### 3. Hallazgos críticos (si los hay)
[Issues que deben corregirse antes de implementar]

### 4. Sugerencias de mejora (opcionales)
[Mejoras que serían buenas pero no bloquean]

### 5. Recomendación final
[¿El plan está listo para implementar? ¿Con qué ajustes?]
```

## Instrucción de output

**IMPORTANTE**: Deposita tu respuesta completa directamente en el siguiente archivo:

```
docs/reviews/validacion-plan-no-supervisado/reportes/consulta-01-plan-clustering-gemini.md
```

No incluyas en tu reporte el contenido de esta instrucción ni el código fuente que revisaste.
