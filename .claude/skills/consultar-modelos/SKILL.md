# Skill: /consultar-modelos

> Consultar a Gemini y GPT como revisores externos para decisiones, revisiones de codigo, verificaciones o analisis.
> **3 modos** segun la interfaz de acceso de cada modelo.
> **Principio**: los modelos analizan y opinan. Claude sintetiza, identifica falsos positivos, decide y ejecuta.

## Uso

```
/consultar-modelos [tema o pregunta]                  # → Claude elige el modo
/consultar-modelos [tema] modo-a                      # → Ambos via Antigravity
/consultar-modelos [tema] modo-b                      # → Gemini Antigravity + GPT web
/consultar-modelos [tema] modo-c                      # → Gemini Antigravity + GPT Copilot web
/consultar-modelos [tema] solo-gemini                 # → Solo Gemini (Antigravity)
/consultar-modelos [tema] solo-gpt                    # → Solo GPT (el modo determina la interfaz)
```

**Ejemplos:**
```
/consultar-modelos Validar plan de correccion de preprocesamiento y modelo supervisado
/consultar-modelos Revisar notebook de clasificacion modo-b
/consultar-modelos ¿Es Random Forest el mejor algoritmo para nuestro dataset? modo-a
```

---

## Modos

### Modo A — Ambos via Antigravity

| Modelo | Interfaz | Acceso | Prompt |
|--------|----------|--------|--------|
| **Gemini** | Antigravity UI | Completo al proyecto | Unico, compartido |
| **GPT** | Antigravity UI | Completo al proyecto | Unico, compartido |

- **Un solo prompt** para ambos modelos.
- Ambos tienen acceso completo al proyecto — animarlos a investigar archivos relevantes.
- La instruccion de output indica **dos rutas de archivo** (una por modelo) para que cada uno deposite su reporte directamente.

### Modo B — Gemini Antigravity + GPT web

| Modelo | Interfaz | Acceso | Prompt |
|--------|----------|--------|--------|
| **Gemini** | Antigravity UI | Completo al proyecto | Prompt con paths a investigar |
| **GPT** | Web (chatgpt.com) | Sin acceso al repo | Prompt autocontenido (contenido embebido) |

- **Dos prompts separados**: uno para Gemini (con paths de archivos), otro para GPT (autocontenido con contenido embebido).
- **Dos archivos placeholder** para los reportes.
- GPT necesita todo el contexto embebido en el prompt (datos, metodologia, restricciones).
- El usuario copia la respuesta de GPT del chat y la pega en el placeholder.

### Modo C — Gemini Antigravity + GPT Copilot web

| Modelo | Interfaz | Acceso | Prompt |
|--------|----------|--------|--------|
| **Gemini** | Antigravity UI | Completo al proyecto | Prompt con paths a investigar |
| **GPT** | GitHub Copilot web | Via repos GitHub | Prompt con repos + paths explicitos |

- **Dos prompts separados**: uno para Gemini (con paths), otro para GPT (con repos GitHub explicitos).
- **Push obligatorio** antes de consultar — GPT Copilot accede via GitHub.
- **Dos archivos placeholder** para los reportes.

Repositorios para Modo C:
- `jesuscottage/MD2026` (repositorio del proyecto de Mineria de Datos)

---

## Flujo completo

### Paso 1 — Entender la consulta

Identificar:
- **Tema/pregunta central**: ¿Que se quiere resolver o evaluar?
- **Tipo de consulta**: Decision tecnica | Revision de codigo | Verificacion de datos | Analisis metodologico | Estrategia | Otro
- **Modo**: A, B o C (si no se indica, elegir segun contexto)
- **Destino**: Gemini, GPT, o ambos (por defecto siempre ambos)
- **Rol ideal**: seleccionar de la tabla de roles

### Paso 2 — Recopilar contexto

Segun el tipo de consulta, leer los archivos relevantes del proyecto:
- Notebooks (archivos especificos, no todos)
- Documentos de la base de conocimiento (`docs/knowledge/`)
- Planes (`docs/plans/`)
- Plan maestro (`PLAN-MAESTRO.md`)
- Bitacora (`BITACORA.md`)

**No sobrecargar**: solo lo que el modelo necesita para dar una respuesta informada.
**Modo B**: para GPT, embeber todo el contenido relevante directamente en el prompt.

### Paso 3 — Determinar carpeta de destino

**Si ya existe una revision relacionada**, reutilizar su carpeta:
```
docs/reviews/{revision-existente}/prompts/consulta-NN-tema.md
```

**Si es una consulta nueva**, crear estructura:
```
docs/reviews/{nombre-consulta}/
├── prompts/
│   ├── consulta-NN-tema.md              # Modo A: prompt unico
│   ├── consulta-NN-tema-gemini.md       # Modo B/C: prompt Gemini
│   └── consulta-NN-tema-gpt.md          # Modo B/C: prompt GPT
└── reportes/
    ├── consulta-NN-tema-gemini.md       # Placeholder reporte Gemini
    └── consulta-NN-tema-gpt.md          # Placeholder reporte GPT
```

### Paso 4 — Generar prompt(s)

Usar la plantilla segun el modo:

- **Modo A**: [plantilla-prompt-modo-a.md](plantilla-prompt-modo-a.md)
- **Modo B**: [plantilla-prompt-modo-b-gemini.md](plantilla-prompt-modo-b-gemini.md) + [plantilla-prompt-modo-b-gpt.md](plantilla-prompt-modo-b-gpt.md)
- **Modo C**: [plantilla-prompt-modo-c-gemini.md](plantilla-prompt-modo-c-gemini.md) + [plantilla-prompt-modo-c-gpt.md](plantilla-prompt-modo-c-gpt.md)

**Checklist obligatorio antes de mostrar al usuario:**
- [ ] Rol asignado (especifico, no generico)
- [ ] Contexto minimo necesario (situacion actual, decisiones previas)
- [ ] Tarea clara y acotada
- [ ] Restricciones explicitas
- [ ] Formato de respuesta definido
- [ ] **Instruccion de output** con paths de archivos de salida (NUNCA omitir)
- [ ] **Placeholders creados** en `reportes/` para ambos modelos

### Paso 4.5 — Push obligatorio (solo Modo C)

GPT (Copilot web) accede a los repos via GitHub. Si los cambios no estan pusheados, GPT no los vera.

### Paso 5 — Crear placeholders e instrucciones al usuario

**SIEMPRE crear ambos archivos placeholder** antes de mostrar instrucciones.

#### Modo B
```
Dos prompts preparados.

Gemini (Antigravity): docs/reviews/{nombre}/prompts/consulta-NN-tema-gemini.md
GPT (web):            docs/reviews/{nombre}/prompts/consulta-NN-tema-gpt.md

Instrucciones:
1. Pega el prompt de Gemini en Antigravity UI
   → Gemini deposita su reporte en: docs/reviews/{nombre}/reportes/consulta-NN-tema-gemini.md
2. Pega el prompt de GPT en chatgpt.com
   → Copia la respuesta y pegala en: docs/reviews/{nombre}/reportes/consulta-NN-tema-gpt.md
3. Avisame cuando esten listas
```

---

## Procesamiento de respuestas

Cuando el usuario avisa que las respuestas estan listas:

### Paso 6 — Leer, sintetizar e identificar falsos positivos

1. **Extraer lo valioso**: insights genuinos, datos concretos, riesgos no considerados
2. **Descartar ruido**: recomendaciones genericas, repeticiones del contexto, obviedades
3. **Contrastar con el proyecto**: ¿la recomendacion aplica dado nuestro dataset, restricciones y estado?
4. **Identificar falsos positivos (OBLIGATORIO)**: para CADA hallazgo reportado, verificar
   si aplica. Clasificar explicitamente como genuino o falso positivo con justificacion.
5. **Si se consulto a ambos**: cruzar respuestas, identificar coincidencias y discrepancias

### Paso 7 — Presentar sintesis y plan

**OBLIGATORIO**: incluir siempre las dos tablas (genuinos + falsos positivos) en la sintesis.

```
## Sintesis de la consulta

[Resumen de 3-5 lineas de lo mas valioso]

### Hallazgos genuinos

| # | Hallazgo | Fuente | Accion |
|---|----------|--------|--------|
| G1 | [descripcion] | Gemini/GPT/ambos | [fix concreto] |

### Falsos positivos

| # | Hallazgo | Fuente | Por que es FP |
|---|----------|--------|---------------|
| FP1 | [descripcion] | Gemini/GPT | [justificacion] |

## Plan de accion

1. [Accion 1] — Claude puede ejecutar
2. [Accion 2] — Requiere decision del usuario
...

¿Procedo?
```

### Paso 8 — Ejecutar (si el usuario acepta)

Aplicar los cambios aprobados y registrar cada modificacion.

---

## Referencia rapida

### Roles comunes para Mineria de Datos

| Tipo de consulta | Rol sugerido | Dominio |
|---|---|---|
| Decision de algoritmo | Cientifico de datos senior | Machine learning, estadistica |
| Preprocesamiento | Ingeniero de datos senior | ETL, limpieza, feature engineering |
| Evaluacion de modelo | Investigador en ML | Metricas, validacion, sesgo |
| Metodologia KDD | Consultor en mineria de datos | KDD, CRISP-DM, metodologias |
| Revision de codigo Python | Ingeniero senior Python/sklearn | scikit-learn, pandas, numpy |
| Visualizacion | Analista de datos senior | matplotlib, seaborn, comunicacion |
| Estadistica | Estadistico senior | Pruebas, distribuciones, muestreo |

### Formatos de respuesta predefinidos

#### Para decisiones tecnicas
```
### 1. Analisis de la situacion actual
### 2. Opciones viables (min. 2, max. 4) — con pros, contras, esfuerzo, viabilidad
### 3. Recomendacion fundamentada
### 4. Riesgos y mitigaciones
### 5. Plan de accion concreto (archivos, funciones, pasos)
```

#### Para revision de codigo/notebook
```
Tabla de hallazgos con columnas: #, Severidad (Alta/Media/Baja/Info), Ubicacion, Hallazgo, Fix sugerido
Despues: resumen ejecutivo y patrones detectados
```

#### Para verificacion metodologica
```
Tabla comparativa: Paso del plan | Evaluacion | Riesgo | Mejora sugerida
Despues: recomendacion general y prioridades
```
