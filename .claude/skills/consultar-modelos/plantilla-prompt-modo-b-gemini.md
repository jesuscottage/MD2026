# Plantilla de Prompt — Modo B: Gemini (Antigravity)

> **Uso**: Prompt para Gemini via Antigravity. Tiene acceso completo al proyecto.
> Se le anima a investigar archivos del proyecto y depositar su reporte directamente.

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

## Archivos de referencia

Antes de responder, investiga a fondo los siguientes archivos del proyecto. Lee todo lo que necesites para dar una respuesta bien fundamentada:

{ARCHIVOS}

Si consideras que hay otros archivos relevantes que no estan en la lista, investigalos tambien.

## Tarea

{TAREA}

## Restricciones

{RESTRICCIONES}

## Formato de respuesta

{FORMATO}

## Instruccion de output

**IMPORTANTE**: Deposita tu respuesta completa directamente en el siguiente archivo:

```
{RUTA_REPORTE}-gemini.md
```

No incluyas en tu reporte el contenido de esta instruccion ni el codigo fuente que revisaste.
````

---

## Variables

| Variable | Descripcion |
|---|---|
| `{TITULO}` | Titulo descriptivo de la consulta |
| `{ROL}` | Rol experto asignado |
| `{DOMINIO}` | Area de expertise |
| `{DESCRIPCION_BREVE}` | Una linea describiendo el proyecto (default: "Clasificacion y clustering de viviendas ENIGH 2024 con metodologia KDD") |
| `{CONTEXTO}` | Situacion actual, decisiones previas |
| `{ARCHIVOS}` | Lista de paths relativos a investigar |
| `{TAREA}` | Que se espera del modelo |
| `{RESTRICCIONES}` | Limitaciones tecnicas, metodologicas, de formato |
| `{FORMATO}` | Estructura esperada de la respuesta |
| `{RUTA_REPORTE}` | Path relativo base (sin sufijo). Ejemplo: `docs/reviews/{nombre}/reportes/consulta-01-tema` |
