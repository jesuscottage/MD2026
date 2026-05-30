#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera el reporte final del Proyecto de Mineria de Datos 2026-2.
Crea docs/entregables/reporte-final.docx y, si Word esta disponible, convierte a PDF.
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ── Rutas ─────────────────────────────────────────────────────────────────────
BASE_DIR       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIGURES_DIR    = os.path.join(BASE_DIR, "results", "figures")
ENTREGABLES_DIR = os.path.join(BASE_DIR, "docs", "entregables")
ASSETS_DIR     = os.path.join(BASE_DIR, "assets")
LOGO_FI        = os.path.join(ASSETS_DIR, "logo_1.png")
LOGO_UNAM      = os.path.join(ASSETS_DIR, "logo_2.png")
OUT_DOCX       = os.path.join(ENTREGABLES_DIR, "reporte-final.docx")
OUT_PDF        = os.path.join(ENTREGABLES_DIR, "reporte-final.pdf")

# ── Colores ───────────────────────────────────────────────────────────────────
AZUL      = RGBColor(0x1F, 0x4E, 0x79)
NEGRO     = RGBColor(0x00, 0x00, 0x00)
GRIS      = RGBColor(0x55, 0x55, 0x55)
GRIS_CLARO = RGBColor(0x88, 0x88, 0x88)
HEX_AZUL  = "1F4E79"
HEX_CLARO = "D6E4F0"
HEX_GRIS  = "CCCCCC"


# ══════════════════════════════════════════════════════════════════════════════
# Helpers XML
# ══════════════════════════════════════════════════════════════════════════════

def set_cell_bg(cell, hex_color: str):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def remove_cell_borders(cell):
    tc     = cell._tc
    tcPr   = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "none")
        b.set(qn("w:sz"), "0")
        b.set(qn("w:color"), "FFFFFF")
        tcBorders.append(b)
    tcPr.append(tcBorders)


def add_hrule(doc, color: str = HEX_GRIS, thickness: int = 6):
    p    = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    pPr  = p._p.get_or_add_pPr()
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
    n.font.name  = "Calibri"
    n.font.size  = Pt(10)
    n.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.JUSTIFY
    n.paragraph_format.space_after  = Pt(6)
    n.paragraph_format.space_before = Pt(0)
    n.paragraph_format.line_spacing = Pt(14)

    h1 = st["Heading 1"]
    h1.font.name  = "Calibri"
    h1.font.size  = Pt(13)
    h1.font.bold  = True
    h1.font.color.rgb = AZUL
    h1.paragraph_format.space_before    = Pt(20)
    h1.paragraph_format.space_after     = Pt(8)
    h1.paragraph_format.alignment       = WD_ALIGN_PARAGRAPH.LEFT
    h1.paragraph_format.keep_with_next  = True

    h2 = st["Heading 2"]
    h2.font.name  = "Calibri"
    h2.font.size  = Pt(11)
    h2.font.bold  = True
    h2.font.color.rgb = NEGRO
    h2.paragraph_format.space_before    = Pt(14)
    h2.paragraph_format.space_after     = Pt(6)
    h2.paragraph_format.alignment       = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.keep_with_next  = True


# ══════════════════════════════════════════════════════════════════════════════
# Primitivas de contenido
# ══════════════════════════════════════════════════════════════════════════════

def body(doc, text: str, space_after: float = 8) -> None:
    p = doc.add_paragraph(text, style="Normal")
    p.paragraph_format.space_after = Pt(space_after)


def caption(doc, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(12)
    r = p.add_run(text)
    r.italic    = True
    r.font.size = Pt(9)
    r.font.name = "Calibri"
    r.font.color.rgb = GRIS


def figure(doc, filename: str, caption_text: str, width: float = 5.2) -> None:
    path = os.path.join(FIGURES_DIR, filename)
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(2)
    if os.path.exists(path):
        p.add_run().add_picture(path, width=Inches(width))
    else:
        r = p.add_run(f"[Figura no disponible: {filename}]")
        r.font.size = Pt(9)
        r.font.color.rgb = GRIS
    caption(doc, caption_text)


def figure_pair(doc, fn_left: str, fn_right: str, cap: str, width: float = 2.75) -> None:
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for fn, cell in zip([fn_left, fn_right], t.rows[0].cells):
        remove_cell_borders(cell)
        p    = cell.paragraphs[0]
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
    n_cols = len(headers)
    t      = doc.add_table(rows=1 + len(rows), cols=n_cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"

    for row in t.rows:
        for i, w in enumerate(col_widths_inches):
            row.cells[i].width = Inches(w)

    hrow = t.rows[0]
    for i, h in enumerate(headers):
        cell = hrow.cells[i]
        set_cell_bg(cell, HEX_AZUL)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        r.font.size      = Pt(9)
        r.font.name      = "Calibri"

    for ri, row_data in enumerate(rows):
        bg   = "FFFFFF" if ri % 2 == 0 else HEX_CLARO
        drow = t.rows[ri + 1]
        for ci, val in enumerate(row_data):
            cell = drow.cells[ci]
            set_cell_bg(cell, bg)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after  = Pt(3)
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
    sec.page_width    = Inches(8.5)
    sec.page_height   = Inches(11)
    sec.left_margin   = Inches(1.2)
    sec.right_margin  = Inches(1.2)
    sec.top_margin    = Inches(1.0)
    sec.bottom_margin = Inches(1.0)

    configure_styles(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # PORTADA (estilo CGEIHC-P: logos en un solo parrafo centrado)
    # ─────────────────────────────────────────────────────────────────────────

    # Espaciado superior
    for _ in range(2):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)

    # Logos en un parrafo centrado con espacio entre ellos
    p_logos = doc.add_paragraph()
    p_logos.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logos.paragraph_format.space_after = Pt(8)
    if os.path.exists(LOGO_FI):
        p_logos.add_run().add_picture(LOGO_FI, height=Inches(1.0))
    p_logos.add_run("          ")   # espacio entre logos
    if os.path.exists(LOGO_UNAM):
        p_logos.add_run().add_picture(LOGO_UNAM, height=Inches(1.0))

    # Nombre de institucion
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(2)
    r1 = p_inst.add_run("Universidad Nacional Autonoma de Mexico")
    r1.bold = True; r1.font.size = Pt(14); r1.font.color.rgb = AZUL; r1.font.name = "Calibri"

    p_fi = doc.add_paragraph()
    p_fi.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fi.paragraph_format.space_after = Pt(16)
    r2 = p_fi.add_run("Facultad de Ingenieria")
    r2.font.size = Pt(13); r2.font.name = "Calibri"; r2.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    add_hrule(doc, color=HEX_AZUL, thickness=8)

    # Titulo principal
    p_tit = doc.add_paragraph()
    p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tit.paragraph_format.space_before = Pt(18)
    p_tit.paragraph_format.space_after  = Pt(8)
    rt = p_tit.add_run(
        "Prediccion y Segmentacion del Estrato Socioeconomico\n"
        "de Viviendas en Nuevo Leon\n"
        "mediante Tecnicas de Mineria de Datos"
    )
    rt.bold = True; rt.font.size = Pt(17); rt.font.color.rgb = AZUL; rt.font.name = "Calibri"

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(18)
    rs = p_sub.add_run("Proyecto Final — Mineria de Datos")
    rs.font.size = Pt(12); rs.font.name = "Calibri"; rs.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    add_hrule(doc, color=HEX_AZUL, thickness=8)
    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # Metadata del proyecto
    mt = doc.add_table(rows=3, cols=2)
    mt.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta = [
        ("Materia:", "Mineria de Datos"),
        ("Docente:", "Ing. Hector Bautista Vazquez"),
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

    p_al = doc.add_paragraph()
    p_al.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ral = p_al.add_run("Alumnos")
    ral.bold = True; ral.font.size = Pt(11); ral.font.name = "Calibri"

    for alumno in ["Gutierrez Preza Diego", "Carreno Limones Andre", "Hernandez Cabanas Jesus"]:
        pa = doc.add_paragraph()
        pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pa.paragraph_format.space_after = Pt(4)
        ra = pa.add_run(alumno)
        ra.font.size = Pt(11); ra.font.name = "Calibri"

    doc.add_page_break()

    # ─────────────────────────────────────────────────────────────────────────
    # BITACORA DE COLABORACION
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("Bitacora de colaboracion", level=1)

    bit_headers = ["Fecha", "Actividad", "Notas"]
    bit_rows = [
        ["01/05/2026",
         "Seleccion de entidad federativa y fuente de datos",
         "ENIGH 2024, filtro Nuevo Leon (3,767 registros)"],
        ["06/05/2026",
         "Analisis exploratorio y seleccion de atributos",
         "5 atributos confirmados con matriz de correlacion"],
        ["10/05/2026",
         "Preprocesamiento y limpieza del dataset",
         "13 nulos + 4 outliers eliminados; 3,750 registros limpios"],
        ["15/05/2026",
         "Transformacion y particionamiento train/test",
         "Division 80/20 estratificada por est_socio"],
        ["19/05/2026",
         "Entrenamiento y evaluacion del modelo supervisado",
         "Random Forest + Gradient Boosting con GridSearchCV"],
        ["23/05/2026",
         "Entrenamiento y evaluacion del modelo no supervisado",
         "K-Means K=5; silueta=0.42, pureza=0.61"],
        ["28/05/2026",
         "Redaccion del reporte y preparacion de entregables",
         "Documento final, presentacion y notebooks Colab"],
    ]
    styled_table(doc, bit_headers, bit_rows, [1.0, 2.6, 2.6])

    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    add_hrule(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # RESUMEN
    # ─────────────────────────────────────────────────────────────────────────
    p_rh = doc.add_paragraph()
    p_rh.paragraph_format.space_before = Pt(10)
    p_rh.paragraph_format.space_after  = Pt(6)
    rh = p_rh.add_run("Resumen")
    rh.bold = True; rh.font.size = Pt(11); rh.font.name = "Calibri"

    body(doc,
        "Este proyecto aplica la metodologia de Descubrimiento de Conocimiento en Bases de Datos (KDD) "
        "sobre la Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024, publicada por el "
        "INEGI. El universo de analisis es Nuevo Leon, con 3,750 registros tras el preprocesamiento. "
        "El objetivo es doble: predecir el estrato socioeconomico de una vivienda a partir de cinco "
        "caracteristicas fisicas y de servicios, y descubrir agrupaciones naturales por nivel de "
        "infraestructura. El modelo supervisado de Gradient Boosting alcanzo 65.1% de exactitud, "
        "confirmando la hipotesis propuesta. El clustering K-Means con K=5 obtuvo coeficiente de "
        "silueta de 0.42 y pureza de 0.61, revelando cinco perfiles de infraestructura diferenciados "
        "que se alinean con los estratos socioeconomicos."
    )

    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_after = Pt(10)
    rkb = p_kw.add_run("Palabras clave: ")
    rkb.bold = True; rkb.italic = True; rkb.font.size = Pt(9); rkb.font.name = "Calibri"
    rkt = p_kw.add_run(
        "mineria de datos, KDD, ENIGH 2024, estrato socioeconomico, clasificacion, "
        "clustering, Random Forest, Gradient Boosting, K-Means, Nuevo Leon."
    )
    rkt.italic = True; rkt.font.size = Pt(9); rkt.font.name = "Calibri"

    add_hrule(doc)

    # ─────────────────────────────────────────────────────────────────────────
    # 1. INTRODUCCION
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("1. Introduccion", level=1)

    body(doc,
        "La desigualdad en las condiciones de vivienda es uno de los indicadores mas directos de la "
        "estratificacion socioeconomica en Mexico. Segun el INEGI (2024), la Encuesta Nacional de "
        "Ingresos y Gastos de los Hogares (ENIGH) 2024 registra informacion de 90,324 viviendas a "
        "nivel nacional, capturando 82 variables que describen materiales de construccion, servicios "
        "disponibles y caracteristicas fisicas de los hogares. Este acervo representa una oportunidad "
        "para aplicar tecnicas de mineria de datos que permitan identificar patrones y relaciones "
        "subyacentes entre la infraestructura habitacional y el nivel socioeconomico de sus ocupantes."
    )
    body(doc,
        "La metodologia KDD (Knowledge Discovery in Databases), propuesta por Fayyad, Piatetsky-Shapiro "
        "y Smyth (1996), ofrece un marco sistematico para transformar datos crudos en conocimiento "
        "accionable, articulando etapas de seleccion, preprocesamiento, transformacion, mineria y "
        "evaluacion. Esta metodologia permite abordar dos preguntas complementarias: que tan bien "
        "predicen las caracteristicas fisicas de una vivienda su estrato socioeconomico, y existen "
        "agrupaciones naturales de viviendas por nivel de infraestructura que reflejen diferencias "
        "socioeconomicas estructurales."
    )
    body(doc,
        "Nuevo Leon se selecciono como entidad de analisis por presentar diversidad representativa en "
        "los cuatro estratos socioeconomicos —bajo (9.8%), medio bajo (56.7%), medio alto (19.8%) y "
        "alto (13.8%)—, asi como contrastes entre zonas urbanas y rurales. La hipotesis del proyecto "
        "propone que las caracteristicas fisicas de la vivienda permiten predecir el estrato "
        "socioeconomico con una exactitud superior al 65%, y que las viviendas se agrupan "
        "naturalmente en clusters diferenciados por nivel de infraestructura."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # 2. METODOLOGIA
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("2. Metodologia", level=1)

    # 2.1
    doc.add_heading("2.1 Fuente de datos y universo de analisis", level=2)
    body(doc,
        "La fuente de datos es la ENIGH 2024 publicada por el INEGI. Se utilizo la tabla de viviendas, "
        "con 90,324 registros y 82 variables a nivel nacional. El universo de analisis se restringio "
        "a Nuevo Leon (clave de entidad 19), filtrando por los primeros dos digitos del campo "
        "ubica_geo, obteniendo 3,767 registros iniciales."
    )

    # 2.2
    doc.add_heading("2.2 Seleccion de variables", level=2)
    body(doc,
        "Se calculo la correlacion de Pearson de cada variable con la etiqueta est_socio. Los cinco "
        "atributos con mayor correlacion y mayor diversidad dimensional fueron seleccionados. Se "
        "descarto tam_loc (|r| = 0.593) por representar contexto territorial, no una caracteristica "
        "fisica de la vivienda; y se evito la redundancia entre las variables retenidas."
    )

    var_h = ["Variable", "Correlacion con est_socio", "Dimension que captura"]
    var_r = [
        ["mat_pisos",  "+0.516", "Calidad de materiales de construccion"],
        ["drenaje",    "-0.495", "Infraestructura sanitaria"],
        ["focos",      "+0.488", "Equipamiento electrico"],
        ["agua_ent",   "-0.403", "Acceso a servicios de agua"],
        ["num_cuarto", "+0.320", "Tamano fisico de la vivienda"],
    ]
    styled_table(doc, var_h, var_r, [1.3, 1.9, 3.0])
    caption(doc, "Tabla 1. Variables seleccionadas y su correlacion con el estrato socioeconomico.")
    figure(doc, "02-correlacion-est-socio.png",
           "Figura 1. Correlacion de variables con est_socio. "
           "Los cinco atributos seleccionados se muestran resaltados.",
           width=5.5)

    # 2.3
    doc.add_heading("2.3 Preprocesamiento y limpieza", level=2)
    body(doc,
        "El dataset de Nuevo Leon presento 13 valores nulos en la variable focos y 4 registros con "
        "valores inverosimiles (focos > 50: valores de 60, 60, 60 y 99). Ambos grupos fueron "
        "eliminados, resultando en 3,750 registros limpios. No se encontraron registros duplicados. "
        "Las variables ordinales (mat_pisos, agua_ent, drenaje) se mantuvieron en su codificacion "
        "numerica original, preservando el orden natural de las categorias."
    )
    figure(doc, "04-boxplots-por-estrato.png",
           "Figura 2. Distribucion de los cinco atributos por estrato socioeconomico (post-limpieza). "
           "Se observa tendencia monotona entre estratos para todas las variables.",
           width=5.8)

    # 2.4
    doc.add_heading("2.4 Transformacion y particionamiento", level=2)
    body(doc,
        "Se separaron las cinco variables predictoras (X) de la etiqueta est_socio (y). El dataset se "
        "dividio en conjunto de entrenamiento (80%, 3,000 registros) y conjunto de prueba (20%, 750 "
        "registros), con particionamiento estratificado para preservar la distribucion de clases. No "
        "se aplico one-hot encoding dado que las variables ordinales mantienen un orden natural "
        "compatible con los algoritmos de ensamble."
    )

    # 2.5
    doc.add_heading("2.5 Modelo supervisado — Clasificacion", level=2)
    body(doc,
        "Se entrenaron dos algoritmos: Random Forest y Gradient Boosting. La metrica principal fue "
        "macro F1 —en lugar de exactitud— para penalizar el desbalance de clases: el 56.7% de los "
        "registros pertenecen al estrato medio bajo, por lo que un modelo que predice siempre esa "
        "clase obtendria 56.8% de exactitud sin aprender nada. Random Forest se configuro con "
        "class_weight='balanced' y se optimizo mediante GridSearchCV con validacion cruzada de 5 "
        "pliegues. Gradient Boosting se evaluo con la misma estrategia de optimizacion."
    )

    # 2.6
    doc.add_heading("2.6 Modelo no supervisado — Clustering", level=2)
    body(doc,
        "Se aplico StandardScaler a las cinco variables antes de K-Means, ya que el algoritmo utiliza "
        "distancia euclidiana y las variables tienen escalas distintas (focos: 0-50 vs. mat_pisos: "
        "1-5 categorias). Se itero K de 2 a 10, calculando inercia (metodo del codo), coeficiente "
        "de silueta y Calinski-Harabasz para cada valor."
    )
    body(doc,
        "El criterio de seleccion de K combino dos filtros: (1) descartar valores donde el cluster "
        "dominante concentrara mas del 75% de los registros —soluciones triviales—, y (2) maximizar "
        "el score combinado normalizado de silueta + Calinski-Harabasz entre los candidatos restantes. "
        "Con este enfoque, K=2 fue descartado porque concentraba el 82% de los registros en un solo "
        "cluster. El resultado fue K=5."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # 3. RESULTADOS
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("3. Resultados", level=1)

    # 3.1 Supervisado
    doc.add_heading("3.1 Modelo supervisado", level=2)
    mod_h = ["Modelo", "Exactitud", "Macro F1", "Exactitud balanceada"]
    mod_r = [
        ["Baseline trivial",             "56.8%", "0.181", "0.250"],
        ["Random Forest optimizado",     "57.2%", "0.556", "0.632"],
        ["Gradient Boosting optimizado", "65.1%", "0.548", "0.520"],
    ]
    styled_table(doc, mod_h, mod_r, [2.6, 1.0, 1.0, 1.6])
    caption(doc,
        "Tabla 2. Comparativa de modelos supervisados. El macro F1 es la metrica principal. "
        "Gradient Boosting confirma la hipotesis con 65.1% de exactitud."
    )
    body(doc,
        "El analisis de importancia de caracteristicas del modelo Random Forest mostro que drenaje "
        "(36%) y focos (23%) son los atributos mas relevantes, seguidos por agua_ent (18%), "
        "mat_pisos (14%) y num_cuarto (10%). La confusion principal ocurre entre clases adyacentes "
        "(medio bajo <-> medio alto), lo cual es esperable dado el solapamiento en sus caracteristicas "
        "fisicas de vivienda."
    )
    figure_pair(doc,
        "05-matriz-confusion.png", "06-curva-roc.png",
        "Figura 3. Matriz de confusion (izquierda) y curvas ROC multiclase (derecha) del modelo "
        "Gradient Boosting. La confusion principal ocurre entre clases adyacentes.",
        width=2.75
    )
    figure(doc, "07-feature-importance.png",
           "Figura 4. Importancia de caracteristicas (Random Forest). "
           "Drenaje y focos dominan la prediccion del estrato socioeconomico.",
           width=5.0)

    # 3.2 No supervisado
    doc.add_heading("3.2 Modelo no supervisado", level=2)
    km_h = ["Metrica", "Valor", "Cumple umbral?"]
    km_r = [
        ["K final",              "5",        "—"],
        ["Coef. de silueta",     "0.42",     "Si (>= 0.30)"],
        ["Calinski-Harabasz",    "2,031.8",  "— (mayor = mejor)"],
        ["ARI",                  "0.13",     "No (< 0.20)"],
        ["Pureza",               "0.61",     "Si (>= 0.60)"],
        ["Hipotesis confirmada", "Si",       "Si"],
    ]
    styled_table(doc, km_h, km_r, [2.1, 1.5, 2.6])
    caption(doc, "Tabla 3. Metricas del modelo K-Means con K=5.")

    body(doc,
        "El ARI por debajo del umbral (0.13 < 0.20) se explica porque el estrato 'Medio bajo' "
        "—56.7% del total— no es homogeneo en infraestructura: abarca tres clusters distintos. "
        "Este es un hallazgo relevante: el estrato 'Medio bajo' agrupa viviendas con niveles de "
        "infraestructura significativamente diferentes, heterogeneidad que la clasificacion supervisada "
        "no puede revelar."
    )

    figure(doc, "08-codo-kmeans.png",
           "Figura 5. Metodo del codo (K-Means). La reduccion de inercia se aplana a partir de K=5.",
           width=5.0)
    figure(doc, "09-silueta-kmeans.png",
           "Figura 6. Coeficiente de silueta y Calinski-Harabasz por K. "
           "K=2 maximiza la silueta pero produce una particion trivial (82% en un cluster).",
           width=5.5)
    figure(doc, "10-clusters-pca.png",
           "Figura 7. Proyeccion PCA 2D de los cinco clusters (varianza explicada: 71.1%). "
           "Los grupos presentan separacion visual clara.",
           width=5.2)
    figure(doc, "12-clusters-vs-estrato.png",
           "Figura 8. Distribucion de estratos socioeconomicos por grupo de infraestructura. "
           "Los clusters extremos ('Muy basica' y 'Muy elevada') muestran la mayor alineacion "
           "con los estratos bajo y alto, respectivamente.",
           width=5.2)

    # 3.3 Perfiles de infraestructura
    doc.add_heading("3.3 Perfiles de infraestructura identificados", level=2)

    cl_h = ["Grupo", "Tamano", "Perfil de infraestructura", "Estrato dominante"]
    cl_r = [
        ["Muy basica",   "8.3%",  "Sin drenaje publico, materiales precarios",    "54% Bajo"],
        ["Basica",       "9.8%",  "Servicios irregulares, pocos cuartos",          "69% Medio bajo"],
        ["Media",        "36.2%", "Agua y drenaje, materiales basicos",            "78% Medio bajo"],
        ["Elevada",      "34.7%", "Materiales buenos, todos los servicios",        "33% Medio alto"],
        ["Muy elevada",  "10.9%", "focos=18 prom., num_cuarto=6, alta calidad",    "52% Alto"],
    ]
    styled_table(doc, cl_h, cl_r, [1.1, 0.75, 3.0, 1.35])
    caption(doc,
        "Tabla 4. Perfiles de los cinco grupos K-Means, ordenados de menor a mayor "
        "nivel de infraestructura."
    )
    body(doc,
        "La figura siguiente muestra la distribucion de cada variable por grupo, confirmando la "
        "gradacion esperada en drenaje, focos y mat_pisos a lo largo del eje de infraestructura."
    )
    figure(doc, "11-perfil-clusters.png",
           "Figura 9. Distribucion de los cinco atributos por grupo de infraestructura. "
           "Se observa gradacion monotona en drenaje, focos y mat_pisos.",
           width=5.8)

    # ─────────────────────────────────────────────────────────────────────────
    # 4. CONCLUSIONES
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_page_break()
    doc.add_heading("4. Conclusiones", level=1)

    doc.add_heading("Conclusion grupal", level=2)
    body(doc,
        "El proyecto confirmo la hipotesis en ambas dimensiones: el modelo supervisado alcanzo 65.1% "
        "de exactitud y el clustering identifico cinco perfiles de infraestructura que se alinean "
        "con los estratos medidos por la ENIGH. El hallazgo principal es que el estrato 'Medio bajo' "
        "engloba viviendas con infraestructuras significativamente distintas, heterogeneidad que el "
        "analisis supervisado no puede revelar por si solo y que el clustering pone de manifiesto. "
        "Dos decisiones metodologicas fueron determinantes: adoptar macro F1 como metrica principal "
        "ante el desbalance de clases, y combinar silueta con Calinski-Harabasz para la seleccion "
        "de K, evitando particiones triviales."
    )

    doc.add_heading("Conclusiones individuales", level=2)

    conclusiones = [
        (
            "Gutierrez Preza Diego",
            "El proyecto me permitio entender como la preparacion de los datos determina en buena "
            "medida la calidad de los modelos. La decision de mantener las variables ordinales como "
            "numericas, en lugar de aplicar one-hot encoding, fue contraintuitiva inicialmente, pero "
            "tiene sentido cuando el algoritmo puede aprovechar el orden natural de las categorias. "
            "El contraste entre los resultados de accuracy y macro F1 me mostro que una sola metrica "
            "puede dar una imagen incompleta del desempeno de un modelo, y que la eleccion de "
            "metricas debe responder al problema, no al algoritmo."
        ),
        (
            "Carreno Limones Andre",
            "Trabajar con datos reales del INEGI me hizo consciente de la importancia del contexto "
            "en el analisis de datos. Las variables no son solo columnas con numeros: cada una "
            "representa una realidad social especifica. La metodologia KDD ofrece un marco para no "
            "perder de vista ese contexto en cada etapa, desde la seleccion de variables hasta la "
            "interpretacion de los clusters. El resultado del modelo supervisado confirma que las "
            "condiciones fisicas de la vivienda son un reflejo parcial pero real del nivel "
            "socioeconomico."
        ),
        (
            "Hernandez Cabanas Jesus",
            "El aspecto mas valioso del proyecto fue aprender a tomar decisiones metodologicas "
            "justificadas en lugar de seguir configuraciones por defecto. La seleccion de K en "
            "K-Means, el manejo del desbalance con class_weight='balanced', y la eleccion del macro "
            "F1 como metrica principal son ejemplos de decisiones que requirieron entender el "
            "problema, no solo aplicar algoritmos. Considero que la mineria de datos sobre encuestas "
            "nacionales tiene un potencial significativo para informar politicas publicas de vivienda, "
            "siempre que los modelos se construyan con rigor metodologico y se interpreten con "
            "honestidad sobre sus limitaciones."
        ),
    ]

    for nombre, texto in conclusiones:
        p_c = doc.add_paragraph()
        p_c.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_c.paragraph_format.space_after = Pt(10)
        rn = p_c.add_run(f"{nombre}: ")
        rn.bold = True; rn.font.size = Pt(10); rn.font.name = "Calibri"
        rt = p_c.add_run(texto)
        rt.font.size = Pt(10); rt.font.name = "Calibri"

    # ─────────────────────────────────────────────────────────────────────────
    # 5. REFERENCIAS
    # ─────────────────────────────────────────────────────────────────────────
    doc.add_heading("5. Referencias", level=1)

    refs = [
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32.",
        "CONEVAL (2023). Medicion de pobreza en Mexico 2022. Consejo Nacional de Evaluacion de la "
        "Politica de Desarrollo Social. https://www.coneval.org.mx/",
        "Fayyad, U., Piatetsky-Shapiro, G. y Smyth, P. (1996). From data mining to knowledge "
        "discovery in databases. AI Magazine, 17(3), 37-54.",
        "Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. "
        "Annals of Statistics, 29(5), 1189-1232.",
        "Han, J., Kamber, M. y Pei, J. (2011). Data Mining: Concepts and Techniques (3.a ed.). "
        "Morgan Kaufmann.",
        "INEGI (2024). Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024. "
        "Instituto Nacional de Estadistica y Geografia. "
        "https://www.inegi.org.mx/programas/enigh/nc/2024/",
        "MacQueen, J. (1967). Some methods for classification and analysis of multivariate "
        "observations. Proceedings of the 5th Berkeley Symposium on Mathematical Statistics "
        "and Probability, 1(14), 281-297.",
        "Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and "
        "validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53-65.",
    ]

    for ref in refs:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.alignment        = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_r.paragraph_format.left_indent      = Inches(0.25)
        p_r.paragraph_format.first_line_indent = Inches(-0.25)
        p_r.paragraph_format.space_after      = Pt(6)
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
        word    = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        d = word.Documents.Open(os.path.abspath(OUT_DOCX))
        d.SaveAs(os.path.abspath(OUT_PDF), FileFormat=17)
        d.Close()
        word.Quit()
        print(f"PDF guardado:  {OUT_PDF}")
    except Exception as e:
        print(f"Conversion a PDF no disponible ({e}).")
        print("Abre el DOCX en Word y exporta manualmente a PDF.")


if __name__ == "__main__":
    build_docx()
