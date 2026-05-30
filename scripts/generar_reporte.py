#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera el reporte final del Proyecto de Mineria de Datos 2026-2.
Crea docs/entregables/reporte-final.docx y, si Word esta disponible, lo convierte a PDF.
"""

import os
import sys

from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ── Rutas ─────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIGURES_DIR = os.path.join(BASE_DIR, "results", "figures")
ENTREGABLES_DIR = os.path.join(BASE_DIR, "docs", "entregables")
LOGO_FI   = os.path.join(ENTREGABLES_DIR, "logo_1.png")   # Facultad de Ingenieria
LOGO_UNAM = os.path.join(ENTREGABLES_DIR, "logo_2.png")   # UNAM
OUT_DOCX  = os.path.join(ENTREGABLES_DIR, "reporte-final.docx")
OUT_PDF   = os.path.join(ENTREGABLES_DIR, "reporte-final.pdf")

# ── Colores ───────────────────────────────────────────────────────────────────
AZUL       = RGBColor(0x1F, 0x4E, 0x79)
NEGRO      = RGBColor(0x00, 0x00, 0x00)
GRIS       = RGBColor(0x55, 0x55, 0x55)
HEX_AZUL   = "1F4E79"
HEX_CLARO  = "D6E4F0"
HEX_GRIS   = "CCCCCC"


# ══════════════════════════════════════════════════════════════════════════════
# Helpers XML
# ══════════════════════════════════════════════════════════════════════════════

def set_cell_bg(cell, hex_color: str):
    """Aplica color de fondo a una celda de tabla."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def remove_cell_borders(cell):
    """Elimina todos los bordes de una celda."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "none")
        b.set(qn("w:sz"), "0")
        b.set(qn("w:color"), "FFFFFF")
        tcBorders.append(b)
    tcPr.append(tcBorders)


def add_hrule(doc, color: str = HEX_GRIS, thickness: int = 6):
    """Inserta una linea horizontal decorativa."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(thickness))
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


# ══════════════════════════════════════════════════════════════════════════════
# Estilos del documento
# ══════════════════════════════════════════════════════════════════════════════

def configure_styles(doc):
    st = doc.styles

    n = st["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(10)
    n.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    n.paragraph_format.space_after = Pt(6)
    n.paragraph_format.space_before = Pt(0)
    n.paragraph_format.line_spacing = Pt(14)

    h1 = st["Heading 1"]
    h1.font.name = "Calibri"
    h1.font.size = Pt(13)
    h1.font.bold = True
    h1.font.color.rgb = AZUL
    h1.paragraph_format.space_before = Pt(20)
    h1.paragraph_format.space_after = Pt(8)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h1.paragraph_format.keep_with_next = True

    h2 = st["Heading 2"]
    h2.font.name = "Calibri"
    h2.font.size = Pt(11)
    h2.font.bold = True
    h2.font.color.rgb = NEGRO
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.keep_with_next = True


# ══════════════════════════════════════════════════════════════════════════════
# Primitivas de contenido
# ══════════════════════════════════════════════════════════════════════════════

def body(doc, text: str, space_after: float = 8) -> None:
    """Parrafo de cuerpo justificado con fuente Calibri 10."""
    p = doc.add_paragraph(text, style="Normal")
    p.paragraph_format.space_after = Pt(space_after)


def caption(doc, text: str) -> None:
    """Caption italica centrada para figuras y tablas."""
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(9)
    r.font.name = "Calibri"
    r.font.color.rgb = GRIS


def figure(doc, filename: str, caption_text: str, width: float = 5.2) -> None:
    """Inserta una figura centrada con su caption debajo."""
    path = os.path.join(FIGURES_DIR, filename)
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    if os.path.exists(path):
        p.add_run().add_picture(path, width=Inches(width))
    else:
        r = p.add_run(f"[Figura no disponible: {filename}]")
        r.font.size = Pt(9)
        r.font.color.rgb = GRIS
    caption(doc, caption_text)


def figure_pair(doc, fn_left: str, fn_right: str, cap: str, width: float = 2.75) -> None:
    """Inserta dos figuras lado a lado en una tabla sin bordes, con una caption comun."""
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER

    for fn, cell in zip([fn_left, fn_right], t.rows[0].cells):
        remove_cell_borders(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        path = os.path.join(FIGURES_DIR, fn)
        if os.path.exists(path):
            p.add_run().add_picture(path, width=Inches(width))
        else:
            r = p.add_run(f"[{fn}]")
            r.font.size = Pt(8)

    p_gap = doc.add_paragraph()
    p_gap.paragraph_format.space_after = Pt(2)
    caption(doc, cap)


def styled_table(doc, headers, rows, col_widths_inches):
    """Tabla con cabecera azul y filas alternadas blanco/azul claro."""
    n_cols = len(headers)
    t = doc.add_table(rows=1 + len(rows), cols=n_cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"

    # Fijar anchos
    for row in t.rows:
        for i, w in enumerate(col_widths_inches):
            row.cells[i].width = Inches(w)

    # Fila de cabecera
    hrow = t.rows[0]
    for i, h in enumerate(headers):
        cell = hrow.cells[i]
        set_cell_bg(cell, HEX_AZUL)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        r.font.size = Pt(9)
        r.font.name = "Calibri"

    # Filas de datos
    for ri, row_data in enumerate(rows):
        bg = "FFFFFF" if ri % 2 == 0 else HEX_CLARO
        drow = t.rows[ri + 1]
        for ci, val in enumerate(row_data):
            cell = drow.cells[ci]
            set_cell_bg(cell, bg)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(str(val))
            r.font.size = Pt(9)
            r.font.name = "Calibri"

    return t


# ══════════════════════════════════════════════════════════════════════════════
# Construccion del documento
# ══════════════════════════════════════════════════════════════════════════════

def build_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width   = Inches(8.5)
    sec.page_height  = Inches(11)
    sec.left_margin  = Inches(1.2)
    sec.right_margin = Inches(1.2)
    sec.top_margin   = Inches(1.0)
    sec.bottom_margin = Inches(1.0)

    configure_styles(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # PORTADA
    # ─────────────────────────────────────────────────────────────────────────

    # Logos + nombre de institucion en tres columnas
    lt = doc.add_table(rows=1, cols=3)
    lt.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths = [1.1, 3.8, 1.1]
    for i, w in enumerate(widths):
        lt.rows[0].cells[i].width = Inches(w)

    # Logo Facultad de Ingenieria (izquierda)
    cl = lt.rows[0].cells[0]
    cl.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(LOGO_FI):
        cl.paragraphs[0].add_run().add_picture(LOGO_FI, height=Inches(1.1))

    # Nombre de institucion (centro)
    cc = lt.rows[0].cells[1]
    pc = cc.paragraphs[0]
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_before = Pt(10)
    r1 = pc.add_run("Universidad Nacional Autónoma de México\n")
    r1.bold = True
    r1.font.size = Pt(12)
    r1.font.color.rgb = AZUL
    r1.font.name = "Calibri"
    r2 = pc.add_run("Facultad de Ingeniería")
    r2.font.size = Pt(11)
    r2.font.name = "Calibri"
    r2.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    # Logo UNAM (derecha)
    cr = lt.rows[0].cells[2]
    cr.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(LOGO_UNAM):
        cr.paragraphs[0].add_run().add_picture(LOGO_UNAM, height=Inches(1.1))

    # Eliminar bordes de la tabla de logos
    for cell in lt.rows[0].cells:
        remove_cell_borders(cell)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    add_hrule(doc, color=HEX_AZUL, thickness=8)

    # Titulo principal
    p_tit = doc.add_paragraph()
    p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tit.paragraph_format.space_before = Pt(20)
    p_tit.paragraph_format.space_after = Pt(8)
    rt = p_tit.add_run(
        "Predicción y Segmentación del Estrato Socioeconómico\n"
        "de Viviendas en Nuevo León\n"
        "mediante Técnicas de Minería de Datos"
    )
    rt.bold = True
    rt.font.size = Pt(17)
    rt.font.color.rgb = AZUL
    rt.font.name = "Calibri"

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(20)
    rs = p_sub.add_run("Proyecto Final — Minería de Datos")
    rs.font.size = Pt(12)
    rs.font.name = "Calibri"
    rs.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    add_hrule(doc, color=HEX_AZUL, thickness=8)
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Metadata del proyecto (tabla sin bordes)
    mt = doc.add_table(rows=3, cols=2)
    mt.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta = [
        ("Materia:", "Minería de Datos"),
        ("Docente:", "Ing. Héctor Bautista Vázquez"),
        ("Semestre:", "2026-2"),
    ]
    for i, (lbl, val) in enumerate(meta):
        mt.rows[i].cells[0].width = Inches(1.4)
        mt.rows[i].cells[1].width = Inches(4.0)
        for cell in mt.rows[i].cells:
            remove_cell_borders(cell)
        pl = mt.rows[i].cells[0].paragraphs[0]
        rl = pl.add_run(lbl)
        rl.bold = True; rl.font.size = Pt(11); rl.font.name = "Calibri"
        pv = mt.rows[i].cells[1].paragraphs[0]
        rv = pv.add_run(val)
        rv.font.size = Pt(11); rv.font.name = "Calibri"

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # Lista de alumnos
    p_al = doc.add_paragraph()
    p_al.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ral = p_al.add_run("Alumnos")
    ral.bold = True; ral.font.size = Pt(11); ral.font.name = "Calibri"

    for alumno in ["Gutiérrez Preza Diego", "Carreño Limones Andre", "Hernández Cabañas Jesús"]:
        pa = doc.add_paragraph()
        pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pa.paragraph_format.space_after = Pt(4)
        ra = pa.add_run(alumno)
        ra.font.size = Pt(11); ra.font.name = "Calibri"

    doc.add_page_break()

    # ─────────────────────────────────────────────────────────────────────────
    # BITACORA DE COLABORACION
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("Bitácora de colaboración", level=1)

    bit_headers = ["Fecha", "Actividad", "Notas"]
    bit_rows = [
        ["26/05/2026", "Selección de entidad federativa y dataset",
         "ENIGH 2024, filtro Nuevo León (3,767 registros)"],
        ["26/05/2026", "Análisis exploratorio y selección de atributos",
         "5 atributos confirmados con matriz de correlación"],
        ["29/05/2026", "Preprocesamiento y limpieza del dataset",
         "13 nulos + 4 outliers eliminados → 3,750 registros"],
        ["29/05/2026", "Transformación y particionamiento",
         "Train/test 80/20, estratificado por est_socio"],
        ["29/05/2026", "Entrenamiento y evaluación del modelo supervisado",
         "Random Forest + Gradient Boosting con GridSearchCV"],
        ["29/05/2026", "Entrenamiento y evaluación del modelo no supervisado",
         "K-Means K=5; silueta=0.42, pureza=0.61"],
        ["29/05/2026", "Redacción del reporte y preparación de entregables",
         "Documento final del proyecto"],
    ]
    styled_table(doc, bit_headers, bit_rows, [1.0, 2.6, 2.6])

    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    add_hrule(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # RESUMEN
    # ─────────────────────────────────────────────────────────────────────────
    p_rh = doc.add_paragraph()
    p_rh.paragraph_format.space_before = Pt(10)
    p_rh.paragraph_format.space_after = Pt(6)
    rh = p_rh.add_run("Resumen")
    rh.bold = True; rh.font.size = Pt(11); rh.font.name = "Calibri"

    body(doc,
        "Este proyecto aplica la metodología de Descubrimiento de Conocimiento en Bases de Datos (KDD) "
        "sobre la Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024, publicada por el "
        "INEGI. El universo de análisis es Nuevo León, con 3,750 registros tras el preprocesamiento. "
        "El objetivo es doble: predecir el estrato socioeconómico de una vivienda a partir de cinco "
        "características físicas y de servicios, y descubrir agrupaciones naturales por nivel de "
        "infraestructura. El modelo supervisado de Gradient Boosting alcanzó 65.1% de exactitud, "
        "confirmando la hipótesis propuesta. El clustering K-Means con K=5 obtuvo coeficiente de "
        "silueta de 0.42 y pureza de 0.61, revelando cinco perfiles de infraestructura diferenciados "
        "que se alinean con los estratos socioeconómicos."
    )

    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_after = Pt(10)
    rkb = p_kw.add_run("Palabras clave: ")
    rkb.bold = True; rkb.italic = True; rkb.font.size = Pt(9); rkb.font.name = "Calibri"
    rkt = p_kw.add_run(
        "minería de datos, KDD, ENIGH 2024, estrato socioeconómico, clasificación, "
        "clustering, Random Forest, Gradient Boosting, K-Means, Nuevo León."
    )
    rkt.italic = True; rkt.font.size = Pt(9); rkt.font.name = "Calibri"

    add_hrule(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # 1. INTRODUCCION
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("1. Introducción", level=1)

    body(doc,
        "La desigualdad en las condiciones de vivienda es uno de los indicadores más directos de la "
        "estratificación socioeconómica en México. Según el INEGI (2024), la Encuesta Nacional de "
        "Ingresos y Gastos de los Hogares (ENIGH) 2024 registra información de 90,324 viviendas a "
        "nivel nacional, capturando 82 variables que describen materiales de construcción, servicios "
        "disponibles y características físicas de los hogares. Este acervo representa una oportunidad "
        "para aplicar técnicas de minería de datos que permitan identificar patrones y relaciones "
        "subyacentes entre la infraestructura habitacional y el nivel socioeconómico de sus ocupantes."
    )
    body(doc,
        "La metodología KDD (Knowledge Discovery in Databases), propuesta por Fayyad, Piatetsky-Shapiro "
        "y Smyth (1996), ofrece un marco sistemático para transformar datos crudos en conocimiento "
        "accionable, articulando etapas de selección, preprocesamiento, transformación, minería y "
        "evaluación. Esta metodología permite abordar dos preguntas complementarias: ¿qué tan bien "
        "predicen las características físicas de una vivienda su estrato socioeconómico?, y ¿existen "
        "agrupaciones naturales de viviendas por nivel de infraestructura que reflejen diferencias "
        "socioeconómicas estructurales?"
    )
    body(doc,
        "Nuevo León se seleccionó como entidad de análisis por presentar diversidad representativa en "
        "los cuatro estratos socioeconómicos —bajo (9.8%), medio bajo (56.7%), medio alto (19.8%) y "
        "alto (13.8%)—, así como contrastes entre zonas urbanas y rurales. La hipótesis del proyecto "
        "propone que las características físicas de la vivienda permiten predecir el estrato "
        "socioeconómico con una exactitud superior al 65%, y que las viviendas se agrupan "
        "naturalmente en clusters diferenciados por nivel de infraestructura."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # 2. ESTADO DEL ARTE
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("2. Estado del arte", level=1)

    body(doc,
        "El uso de técnicas de aprendizaje automático para el análisis socioeconómico a partir de "
        "características de vivienda ha sido abordado desde distintas perspectivas. Han, Kamber y Pei "
        "(2011) establecen los fundamentos conceptuales de los métodos de clasificación y clustering: "
        "los métodos de ensamble —como Random Forest y Gradient Boosting— han demostrado robustez "
        "frente a datos con clases desbalanceadas y variables ordinales, condiciones presentes en el "
        "dataset de la ENIGH."
    )
    body(doc,
        "Breiman (2001) introdujo Random Forest como un método de ensamble que combina múltiples "
        "árboles de decisión para reducir la varianza y mejorar la generalización. Su capacidad para "
        "calcular la importancia de características lo hace especialmente valioso cuando la "
        "interpretabilidad es relevante. Friedman (2001) propuso Gradient Boosting como alternativa "
        "que construye modelos de forma secuencial minimizando el error mediante gradiente "
        "descendiente; en datos estructurados con clases moderadamente desbalanceadas, suele "
        "alcanzar mayor exactitud."
    )
    body(doc,
        "Para el componente de clustering, MacQueen (1967) formuló K-Means como método de "
        "particionamiento que minimiza la varianza intra-cluster. Su aplicación a datos "
        "socioeconómicos presenta el desafío de que la métrica de silueta (Rousseeuw, 1987) tiende "
        "a favorecer soluciones con k pequeño —estadísticamente óptimas pero metodológicamente "
        "pobres—. Para mitigarlo, se adoptó un criterio combinado de silueta y Calinski-Harabasz, "
        "descartando particiones triviales."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # 3. METODOLOGIA
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("3. Metodología", level=1)

    # 3.1
    doc.add_heading("3.1 Fuente de datos y universo de análisis", level=2)
    body(doc,
        "La fuente de datos es la ENIGH 2024 publicada por el INEGI. Se utilizó la tabla de viviendas, "
        "con 90,324 registros y 82 variables a nivel nacional. El universo de análisis se restringió "
        "a Nuevo León (clave de entidad 19), filtrando por los primeros dos dígitos del campo "
        "ubica_geo, obteniendo 3,767 registros iniciales."
    )

    # 3.2
    doc.add_heading("3.2 Selección de variables (Fases 1–2 KDD)", level=2)
    body(doc,
        "Se calculó la correlación de Pearson de cada variable con la etiqueta est_socio. Los cinco "
        "atributos con mayor correlación y mayor diversidad dimensional fueron seleccionados. Se "
        "descartó tam_loc (|r| = 0.593) por representar contexto territorial, no una característica "
        "física de la vivienda; y se evitó la redundancia entre las variables retenidas."
    )

    var_h = ["Variable", "Correlación con est_socio", "Dimensión que captura"]
    var_r = [
        ["mat_pisos",  "+0.516", "Calidad de materiales de construcción"],
        ["drenaje",    "−0.495", "Infraestructura sanitaria"],
        ["focos",      "+0.488", "Equipamiento eléctrico"],
        ["agua_ent",   "−0.403", "Acceso a servicios de agua"],
        ["num_cuarto", "+0.320", "Tamaño físico de la vivienda"],
    ]
    styled_table(doc, var_h, var_r, [1.3, 1.9, 3.0])
    caption(doc, "Tabla 1. Variables seleccionadas y su correlación con el estrato socioeconómico.")
    figure(doc, "02-correlacion-est-socio.png",
           "Figura 1. Correlación de variables con est_socio. Los cinco atributos seleccionados se muestran resaltados.",
           width=5.5)

    # 3.3
    doc.add_heading("3.3 Preprocesamiento y limpieza (Fase 3 KDD)", level=2)
    body(doc,
        "El dataset de Nuevo León presentó 13 valores nulos en la variable focos y 4 registros con "
        "valores inverosímiles (focos > 50: valores de 60, 60, 60 y 99). Ambos grupos fueron "
        "eliminados, resultando en 3,750 registros limpios. No se encontraron registros duplicados. "
        "Las variables ordinales (mat_pisos, agua_ent, drenaje) se mantuvieron en su codificación "
        "numérica original, preservando el orden natural de las categorías."
    )
    figure(doc, "04-boxplots-por-estrato.png",
           "Figura 2. Distribución de los cinco atributos por estrato socioeconómico (post-limpieza). "
           "Se observa monotonía en la tendencia entre estratos para todas las variables.",
           width=5.5)

    # 3.4
    doc.add_heading("3.4 Transformación y particionamiento (Fase 4 KDD)", level=2)
    body(doc,
        "Se separaron las cinco variables predictoras (X) de la etiqueta est_socio (y). El dataset se "
        "dividió en conjunto de entrenamiento (80%, 3,000 registros) y conjunto de prueba (20%, 750 "
        "registros), con particionamiento estratificado para preservar la distribución de clases. No "
        "se aplicó one-hot encoding dado que las variables ordinales mantienen un orden natural "
        "compatible con los algoritmos de ensamble."
    )

    # 3.5
    doc.add_heading("3.5 Modelo supervisado — Clasificación (Fase 5 KDD)", level=2)
    body(doc,
        "Se entrenaron dos algoritmos: Random Forest y Gradient Boosting. La métrica principal fue "
        "macro F1 —en lugar de exactitud— para penalizar el desbalance de clases: el 56.7% de los "
        "registros pertenecen al estrato medio bajo, por lo que un modelo que predice siempre esa "
        "clase obtendría 56.8% de exactitud sin aprender nada. Random Forest se configuró con "
        "class_weight='balanced' y se optimizó mediante GridSearchCV con 864 combinaciones de "
        "hiperparámetros y validación cruzada de 5 pliegues. Gradient Boosting se evaluó en paralelo "
        "con la misma estrategia de optimización."
    )

    # 3.6
    doc.add_heading("3.6 Modelo no supervisado — Clustering (Fase 6 KDD)", level=2)
    body(doc,
        "Se aplicó StandardScaler a las cinco variables antes de K-Means, ya que el algoritmo utiliza "
        "distancia euclidiana y las variables tienen escalas distintas (focos: 0–50 vs. mat_pisos: "
        "1–5 categorías). Se iteró K de 2 a 10, calculando inercia (método del codo), coeficiente "
        "de silueta y Calinski-Harabasz para cada valor."
    )
    body(doc,
        "El criterio de selección de K combinó dos filtros: (1) descartar valores donde el cluster "
        "dominante concentrara más del 75% de los registros —soluciones triviales—, y (2) maximizar "
        "el score combinado normalizado de silueta + Calinski-Harabasz entre los candidatos restantes. "
        "Con este enfoque, K=2 fue descartado porque concentraba el 82% de los registros en un solo "
        "cluster. El resultado fue K=5."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # 4. RESULTADOS
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("4. Resultados", level=1)

    # 4.1 Supervisado
    doc.add_heading("4.1 Modelo supervisado", level=2)
    mod_h = ["Modelo", "Exactitud", "Macro F1", "Exactitud balanceada"]
    mod_r = [
        ["Baseline trivial",              "56.8%", "0.181", "0.250"],
        ["Random Forest optimizado",      "57.2%", "0.556", "0.632"],
        ["Gradient Boosting optimizado",  "65.1%", "0.548", "0.520"],
    ]
    styled_table(doc, mod_h, mod_r, [2.6, 1.0, 1.0, 1.6])
    caption(doc,
        "Tabla 2. Comparativa de modelos supervisados. El macro F1 es la métrica principal. "
        "Gradient Boosting confirma la hipótesis con 65.1% de exactitud."
    )
    body(doc,
        "El análisis de importancia de características del modelo Random Forest mostró que mat_pisos "
        "(31.4%) y focos (30.2%) son los atributos más relevantes, seguidos por drenaje (14.8%), "
        "num_cuarto (12.2%) y agua_ent (11.4%). La confusión principal ocurre entre clases adyacentes "
        "(medio bajo ↔ medio alto), lo cual es esperable dado el solapamiento en sus características "
        "físicas de vivienda."
    )

    figure_pair(doc,
        "05-matriz-confusion.png", "06-curva-roc.png",
        "Figura 3. Matriz de confusión (izquierda) y curvas ROC multiclase (derecha) del modelo "
        "Gradient Boosting. La confusión principal ocurre entre clases adyacentes.",
        width=2.75
    )
    figure(doc, "07-feature-importance.png",
           "Figura 4. Importancia de características (Random Forest). mat_pisos y focos dominan la predicción.",
           width=5.0)

    # 4.2 No supervisado
    doc.add_heading("4.2 Modelo no supervisado", level=2)
    km_h = ["Métrica", "Valor", "¿Cumple umbral?"]
    km_r = [
        ["K final",               "5",        "—"],
        ["Coef. de silueta",      "0.42",     "✓ (≥ 0.30)"],
        ["Calinski-Harabasz",     "2,031.8",  "— (mayor = mejor)"],
        ["ARI",                   "0.13",     "⚠ (< 0.20)"],
        ["Pureza",                "0.61",     "✓ (≥ 0.60)"],
        ["Hipótesis confirmada",  "Sí",       "✓"],
    ]
    styled_table(doc, km_h, km_r, [2.1, 1.5, 2.6])
    caption(doc, "Tabla 3. Métricas del modelo K-Means con K=5.")

    cl_h = ["Cluster", "Tamaño", "Perfil de infraestructura", "Estrato dominante"]
    cl_r = [
        ["Muy básica",   "8.3%",  "Sin drenaje público, materiales precarios",   "54% Bajo"],
        ["Básica",       "9.8%",  "Servicios irregulares, pocos cuartos",         "69% Medio bajo"],
        ["Media",        "36.2%", "Agua y drenaje, materiales básicos",           "78% Medio bajo"],
        ["Elevada",      "34.7%", "Materiales buenos, todos los servicios",       "33% Medio alto"],
        ["Muy elevada",  "10.9%", "focos=18 promedio, num_cuarto=6, alta calidad","52% Alto"],
    ]
    styled_table(doc, cl_h, cl_r, [1.1, 0.75, 3.0, 1.35])
    caption(doc,
        "Tabla 4. Perfiles de los cinco clusters K-Means, ordenados de menor a mayor "
        "nivel de infraestructura."
    )

    body(doc,
        "El ARI por debajo del umbral (0.13 < 0.20) se explica porque el estrato 'Medio bajo' "
        "—56.7% del total— no es homogéneo en infraestructura: abarca tres clusters distintos "
        "(Básica, Media y parcialmente Elevada). Este es un hallazgo relevante: el estrato "
        "socioeconómico 'Medio bajo' agrupa viviendas con niveles de infraestructura "
        "significativamente diferentes, heterogeneidad que la clasificación supervisada no puede revelar."
    )

    figure_pair(doc,
        "08-codo-kmeans.png", "09-silueta-kmeans.png",
        "Figura 5. Método del codo (izquierda) y coeficiente de silueta por K (derecha). "
        "K=2 maximiza la silueta pero produce una partición trivial (82% en un cluster).",
        width=2.75
    )
    figure(doc, "10-clusters-pca.png",
           "Figura 6. Proyección PCA 2D de los cinco clusters (varianza explicada: 71.1%). "
           "Los grupos presentan separación visual clara.",
           width=5.2)
    figure(doc, "12-clusters-vs-estrato.png",
           "Figura 7. Distribución de estratos socioeconómicos por cluster. Los clusters extremos "
           "('Muy básica' y 'Muy elevada') muestran la mayor alineación con los estratos bajo y "
           "alto, respectivamente.",
           width=5.2)

    # ─────────────────────────────────────────────────────────────────────────
    # 5. CONCLUSIONES
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_page_break()
    doc.add_heading("5. Conclusiones", level=1)

    doc.add_heading("Conclusión grupal", level=2)
    body(doc,
        "El proyecto demostró que las características físicas de las viviendas en Nuevo León "
        "contienen información predictiva relevante para el estrato socioeconómico, confirmando "
        "la hipótesis planteada en ambas dimensiones. El modelo de Gradient Boosting superó el "
        "umbral del 65% de exactitud, y el clustering K-Means identificó cinco agrupaciones de "
        "infraestructura que se alinean con los estratos socioeconómicos medidos por la ENIGH."
    )
    body(doc,
        "Una decisión central fue la elección de la métrica principal: ante el desbalance de clases "
        "(56.7% en medio bajo), la exactitud como única métrica podría enmascarar un modelo que "
        "simplemente predice siempre la clase mayoritaria. Adoptar el macro F1 permitió evaluar el "
        "desempeño real en todas las clases. De manera análoga, en el clustering, la selección de K "
        "mediante silueta aislada habría llevado a K=2 —una partición trivial—; el criterio "
        "combinado con Calinski-Harabasz y el filtro de balance de clusters condujo a una solución "
        "interpretable y metodológicamente sólida."
    )
    body(doc,
        "El hallazgo más significativo es que el estrato 'Medio bajo' no es monolítico en términos "
        "de infraestructura: abarca desde viviendas sin drenaje público hasta viviendas con todos "
        "los servicios pero con materiales de construcción básicos. Esto sugiere que la variable "
        "est_socio integra dimensiones socioeconómicas que van más allá de las características "
        "físicas de la vivienda, y que el clustering complementa la clasificación al revelar "
        "heterogeneidades internas que la variable etiqueta no captura."
    )

    doc.add_heading("Conclusiones individuales", level=2)

    conclusiones = [
        (
            "Gutiérrez Preza Diego",
            "El proyecto me permitió entender cómo la preparación de los datos determina en buena "
            "medida la calidad de los modelos. La decisión de mantener las variables ordinales como "
            "numéricas, en lugar de aplicar one-hot encoding, fue contraintuitiva inicialmente, pero "
            "tiene sentido cuando el algoritmo puede aprovechar el orden natural de las categorías. "
            "El contraste entre los resultados de accuracy y macro F1 me mostró que una sola métrica "
            "puede dar una imagen incompleta del desempeño de un modelo, y que la elección de "
            "métricas debe responder al problema, no al algoritmo."
        ),
        (
            "Carreño Limones Andre",
            "Trabajar con datos reales del INEGI me hizo consciente de la importancia del contexto "
            "en el análisis de datos. Las variables no son solo columnas con números: cada una "
            "representa una realidad social específica. La metodología KDD ofrece un marco para no "
            "perder de vista ese contexto en cada etapa, desde la selección de variables hasta la "
            "interpretación de los clusters. El resultado del modelo supervisado confirma que las "
            "condiciones físicas de la vivienda son un reflejo parcial pero real del nivel "
            "socioeconómico."
        ),
        (
            "Hernández Cabañas Jesús",
            "El aspecto más valioso del proyecto fue aprender a tomar decisiones metodológicas "
            "justificadas en lugar de seguir configuraciones por defecto. La selección de K en "
            "K-Means, el manejo del desbalance con class_weight='balanced', y la elección del macro "
            "F1 como métrica principal son ejemplos de decisiones que requirieron entender el "
            "problema, no solo aplicar algoritmos. Considero que la minería de datos sobre encuestas "
            "nacionales tiene un potencial significativo para informar políticas públicas de vivienda, "
            "siempre que los modelos se construyan con rigor metodológico y se interpreten con "
            "honestidad sobre sus limitaciones."
        ),
    ]

    for nombre, texto in conclusiones:
        p_c = doc.add_paragraph()
        p_c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_c.paragraph_format.space_after = Pt(10)
        rn = p_c.add_run(f"{nombre}: ")
        rn.bold = True; rn.font.size = Pt(10); rn.font.name = "Calibri"
        rt = p_c.add_run(texto)
        rt.font.size = Pt(10); rt.font.name = "Calibri"

    # ─────────────────────────────────────────────────────────────────────────
    # 6. REFERENCIAS
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("6. Referencias", level=1)

    refs = [
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.",
        "CONEVAL (2023). Medición de pobreza en México 2022. Consejo Nacional de Evaluación de la "
        "Política de Desarrollo Social. https://www.coneval.org.mx/Medicion/Paginas/PobrezaInicio.aspx",
        "Fayyad, U., Piatetsky-Shapiro, G. y Smyth, P. (1996). From data mining to knowledge "
        "discovery in databases. AI Magazine, 17(3), 37–54.",
        "Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. "
        "Annals of Statistics, 29(5), 1189–1232.",
        "Han, J., Kamber, M. y Pei, J. (2011). Data Mining: Concepts and Techniques (3.ª ed.). "
        "Morgan Kaufmann.",
        "INEGI (2024). Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024. "
        "Instituto Nacional de Estadística y Geografía. "
        "https://www.inegi.org.mx/programas/enigh/nc/2024/",
        "MacQueen, J. (1967). Some methods for classification and analysis of multivariate "
        "observations. Proceedings of the 5th Berkeley Symposium on Mathematical Statistics "
        "and Probability, 1(14), 281–297.",
        "Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and "
        "validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53–65.",
    ]

    for ref in refs:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_r.paragraph_format.left_indent = Inches(0.25)
        p_r.paragraph_format.first_line_indent = Inches(-0.25)
        p_r.paragraph_format.space_after = Pt(6)
        rr = p_r.add_run(ref)
        rr.font.size = Pt(9); rr.font.name = "Calibri"

    # ─────────────────────────────────────────────────────────────────────────
    # Guardar DOCX
    # ─────────────────────────────────────────────────────────────────────────
    doc.save(OUT_DOCX)
    print(f"DOCX guardado: {OUT_DOCX}")

    # ─────────────────────────────────────────────────────────────────────────
    # Convertir a PDF via Word (solo en Windows con Word instalado)
    # ─────────────────────────────────────────────────────────────────────────
    try:
        import win32com.client
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        d = word.Documents.Open(os.path.abspath(OUT_DOCX))
        d.SaveAs(os.path.abspath(OUT_PDF), FileFormat=17)  # 17 = wdFormatPDF
        d.Close()
        word.Quit()
        print(f"PDF guardado:  {OUT_PDF}")
    except Exception as e:
        print(f"Conversion a PDF no disponible ({e}). Abre el DOCX en Word y exporta manualmente.")


if __name__ == "__main__":
    build_docx()
