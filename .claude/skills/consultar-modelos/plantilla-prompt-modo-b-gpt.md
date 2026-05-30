# Plantilla de Prompt — Modo B: GPT (web, autocontenido)

> **Uso**: Prompt autocontenido para GPT via web (chatgpt.com). GPT NO tiene acceso al proyecto.
> Todo el contexto (datos, metodologia, restricciones) debe estar embebido en el prompt.
> El usuario copia la respuesta del chat y la pega en el placeholder.

---

## Plantilla completa

````markdown
# {TITULO}

## Tu rol

Eres un **{ROL}** con amplia experiencia en **{DOMINIO}**.

## Proyecto

**Proyecto Final Mineria de Datos 2026-2** — {DESCRIPCION_BREVE}

## Contexto

{CONTEXTO}

## Informacion del proyecto relevante

{CONTENIDO_EMBEBIDO}

## Tarea

{TAREA}

## Restricciones

{RESTRICCIONES}

## Formato de respuesta

{FORMATO}

## Instruccion de output

Proporciona tu reporte completo directamente en tu respuesta, formateado en Markdown.
El usuario lo copiara al archivo correspondiente del proyecto.
````

---

## Variables

| Variable | Descripcion | Nota |
|---|---|---|
| `{TITULO}` | Titulo descriptivo | |
| `{ROL}` | Rol experto asignado | |
| `{DOMINIO}` | Area de expertise | |
| `{DESCRIPCION_BREVE}` | Una linea describiendo el proyecto | Default: "Clasificacion y clustering de viviendas ENIGH 2024 con metodologia KDD" |
| `{CONTEXTO}` | Situacion actual, decisiones previas | Mas detallado que para Gemini — GPT no puede investigar |
| `{CONTENIDO_EMBEBIDO}` | Planes, datos, metodologia relevante | Cada seccion con encabezado `###` + contenido |
| `{TAREA}` | Que se espera del modelo | |
| `{RESTRICCIONES}` | Limitaciones | |
| `{FORMATO}` | Estructura esperada de la respuesta | |

### Notas sobre el contenido embebido

- Cada seccion debe estar precedida por su titulo como encabezado `###`
- Incluir el contenido completo (no fragmentos)
- Maximo recomendado: ~3,000 lineas totales para evitar truncamiento
- Priorizar la informacion mas relevante para la tarea
