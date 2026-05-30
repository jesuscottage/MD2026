#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera la presentacion de exposicion del Proyecto de Mineria de Datos 2026-2.
Salida: docs/entregables/presentacion.pptx

Estructura (8 diapositivas):
  1. Portada
  2. Contexto e hipotesis
  3. Fases 1-2: Identificacion y seleccion
  4. Fases 3-4: Preprocesamiento y transformacion
  5. Fase 5: Modelo supervisado
  6. Fase 6: Seleccion de K (problema y solucion)
  7. Fase 6: Resultados del clustering
  8. Conclusiones y decisiones clave
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from lxml import etree

# ── Rutas ─────────────────────────────────────────────────────────────────────
BASE_DIR      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIGURES_DIR   = os.path.join(BASE_DIR, "results", "figures")
ENTREGABLES   = os.path.join(BASE_DIR, "docs", "entregables")
LOGO_FI       = os.path.join(ENTREGABLES, "logo_1.png")
LOGO_UNAM     = os.path.join(ENTREGABLES, "logo_2.png")
OUT_PPTX      = os.path.join(ENTREGABLES, "presentacion.pptx")

# ── Colores ────────────────────────────────────────────────────────────────────
AZUL      = RGBColor(0x1F, 0x4E, 0x79)
AZUL_MED  = RGBColor(0x2E, 0x75, 0xB6)
AZUL_CLAR = RGBColor(0xBF, 0xD7, 0xED)
BLANCO    = RGBColor(0xFF, 0xFF, 0xFF)
NEGRO     = RGBColor(0x00, 0x00, 0x00)
GRIS      = RGBColor(0x55, 0x55, 0x55)
GRIS_CLAR = RGBColor(0xF2, 0xF2, 0xF2)
VERDE     = RGBColor(0x1A, 0x7A, 0x1A)
ROJO      = RGBColor(0xA0, 0x20, 0x20)
NARANJA   = RGBColor(0xB8, 0x76, 0x00)

# ── Dimensiones 16:9 ──────────────────────────────────────────────────────────
SW = Inches(13.33)
SH = Inches(7.5)


# ══════════════════════════════════════════════════════════════════════════════
# Helpers de bajo nivel
# ══════════════════════════════════════════════════════════════════════════════

def set_slide_bg(slide, rgb: RGBColor):
    """Rellena el fondo de la diapositiva con un color solido."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = rgb


def add_rect(slide, left, top, width, height, fill_rgb=None, border_rgb=None, border_pt=0):
    """Agrega un rectangulo con relleno y/o borde opcionales."""
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        left, top, width, height
    )
    if fill_rgb:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_rgb
    else:
        shape.fill.background()
    if border_rgb and border_pt > 0:
        shape.line.color.rgb = border_rgb
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    return shape


def add_textbox(slide, left, top, width, height, text, font_size=18,
                bold=False, italic=False, color=NEGRO, align=PP_ALIGN.LEFT,
                wrap=True, word_wrap=True, v_anchor=None):
    """Agrega un cuadro de texto con formato."""
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf = txb.text_frame
    tf.word_wrap = word_wrap
    if v_anchor:
        tf.vertical_anchor = v_anchor

    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    r.font.name = "Calibri"
    return txb


def add_mltext(slide, left, top, width, height, paragraphs, default_size=16,
               default_color=NEGRO, v_anchor=None):
    """
    Agrega un cuadro de texto con multiples parrafos.
    paragraphs: lista de dicts con keys: text, size, bold, italic, color, align, bullet, indent
    """
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf = txb.text_frame
    tf.word_wrap = True
    if v_anchor:
        tf.vertical_anchor = v_anchor

    first = True
    for item in paragraphs:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()

        p.alignment = item.get("align", PP_ALIGN.LEFT)
        indent = item.get("indent", 0)
        if indent:
            p.level = indent

        # Bullet
        if item.get("bullet", False):
            pPr = p._p.get_or_add_pPr()
            buChar = etree.SubElement(pPr, qn("a:buChar"))
            buChar.set("char", "•")
            buFont = etree.SubElement(pPr, qn("a:buFont"))
            buFont.set("typeface", "Arial")

        r = p.add_run()
        r.text = item.get("text", "")
        r.font.size = Pt(item.get("size", default_size))
        r.font.bold = item.get("bold", False)
        r.font.italic = item.get("italic", False)
        r.font.color.rgb = item.get("color", default_color)
        r.font.name = "Calibri"

    return txb


def add_figure(slide, filename, left, top, width=None, height=None):
    """Agrega una imagen al slide si existe el archivo."""
    path = os.path.join(FIGURES_DIR, filename)
    if os.path.exists(path):
        pic = slide.shapes.add_picture(path, left, top, width=width, height=height)
        return pic
    else:
        # Placeholder cuando la figura no esta disponible
        add_rect(slide, left, top, width or Inches(3), height or Inches(2), GRIS_CLAR)
        add_textbox(slide, left, top, width or Inches(3), height or Inches(2),
                    f"[{filename}]", font_size=9, color=GRIS, align=PP_ALIGN.CENTER)
        return None


def slide_header(slide, title_text, subtitle_text=None):
    """Barra de encabezado azul oscuro con titulo blanco."""
    # Barra de fondo
    add_rect(slide, 0, 0, SW, Inches(1.1), fill_rgb=AZUL)

    # Titulo
    add_textbox(slide, Inches(0.3), Inches(0.08), Inches(12.5), Inches(0.7),
                title_text, font_size=26, bold=True, color=BLANCO)

    # Subtitulo opcional
    if subtitle_text:
        add_textbox(slide, Inches(0.3), Inches(0.72), Inches(12.5), Inches(0.35),
                    subtitle_text, font_size=13, color=AZUL_CLAR)


def chip(slide, left, top, width, height, text, bg=AZUL_CLAR, fg=AZUL, size=13, bold=False):
    """Rectangulo con bordes redondeados (chip/badge)."""
    s = slide.shapes.add_shape(5, left, top, width, height)  # 5 = rounded rect
    s.fill.solid()
    s.fill.fore_color.rgb = bg
    s.line.color.rgb = AZUL_MED
    s.line.width = Pt(0.75)
    tf = s.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = fg
    r.font.name = "Calibri"
    return s


def add_pptx_table(slide, left, top, width, height, headers, rows,
                   col_widths_pct=None, font_size=11):
    """Tabla con cabecera azul y filas alternadas."""
    n_rows = 1 + len(rows)
    n_cols = len(headers)
    t_shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, height)
    table = t_shape.table

    # Distribuir anchos
    if col_widths_pct:
        total_emu = width
        for i, pct in enumerate(col_widths_pct):
            table.columns[i].width = int(total_emu * pct)

    # Cabecera
    for ci, h in enumerate(headers):
        cell = table.cell(0, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = AZUL
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.bold = True
        r.font.size = Pt(font_size)
        r.font.color.rgb = BLANCO
        r.font.name = "Calibri"

    # Datos
    for ri, row_data in enumerate(rows):
        bg = RGBColor(0xFF, 0xFF, 0xFF) if ri % 2 == 0 else RGBColor(0xD6, 0xE4, 0xF0)
        for ci, val in enumerate(row_data):
            cell = table.cell(ri + 1, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if ci > 0 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.size = Pt(font_size)
            r.font.color.rgb = NEGRO
            r.font.name = "Calibri"

    return t_shape


# ══════════════════════════════════════════════════════════════════════════════
# Diapositivas
# ══════════════════════════════════════════════════════════════════════════════

def slide_01_portada(prs):
    """Diapositiva 1: Portada."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    set_slide_bg(slide, BLANCO)

    # Banda superior azul
    add_rect(slide, 0, 0, SW, Inches(1.4), fill_rgb=AZUL)

    # Logos en la banda superior
    if os.path.exists(LOGO_FI):
        slide.shapes.add_picture(LOGO_FI, Inches(0.25), Inches(0.12), height=Inches(1.1))
    if os.path.exists(LOGO_UNAM):
        slide.shapes.add_picture(LOGO_UNAM, Inches(11.98), Inches(0.12), height=Inches(1.1))

    # Nombre de la institucion en la banda superior
    add_textbox(slide, Inches(1.6), Inches(0.2), Inches(10.0), Inches(0.5),
                "Universidad Nacional Autónoma de México  —  Facultad de Ingeniería",
                font_size=14, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(1.6), Inches(0.72), Inches(10.0), Inches(0.45),
                "Minería de Datos  |  Ing. Héctor Bautista Vázquez  |  Semestre 2026-2",
                font_size=11, color=AZUL_CLAR, align=PP_ALIGN.CENTER)

    # Titulo principal (centro)
    add_textbox(slide, Inches(1.0), Inches(1.7), Inches(11.3), Inches(2.0),
                "Predicción y Segmentación del Estrato Socioeconómico\n"
                "de Viviendas en Nuevo León\n"
                "mediante Técnicas de Minería de Datos",
                font_size=28, bold=True, color=AZUL, align=PP_ALIGN.CENTER)

    # Linea decorativa
    add_rect(slide, Inches(3.0), Inches(3.85), Inches(7.33), Inches(0.04), fill_rgb=AZUL_MED)

    # Subtitulo
    add_textbox(slide, Inches(2.5), Inches(3.98), Inches(8.33), Inches(0.45),
                "Proyecto Final — Metodología KDD  |  Dataset: ENIGH 2024 — INEGI",
                font_size=14, color=GRIS, align=PP_ALIGN.CENTER)

    # Nombres de alumnos
    add_textbox(slide, Inches(1.5), Inches(4.65), Inches(10.33), Inches(0.4),
                "Gutiérrez Preza Diego     ·     Carreño Limones Andre     ·     Hernández Cabañas Jesús",
                font_size=13, color=NEGRO, align=PP_ALIGN.CENTER)

    # Banda inferior
    add_rect(slide, 0, SH - Inches(0.3), SW, Inches(0.3), fill_rgb=AZUL)


def slide_02_contexto(prs):
    """Diapositiva 2: Contexto e hipotesis."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Contexto e hipótesis")

    # Columna izquierda: Dataset
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(5.8), Inches(5.75), GRIS_CLAR)
    add_mltext(slide, Inches(0.4), Inches(1.3), Inches(5.6), Inches(1.0),
               [{"text": "Fuente de datos", "size": 15, "bold": True, "color": AZUL}])

    items_ctx = [
        {"text": "ENIGH 2024 (INEGI)", "size": 13, "bold": True, "color": NEGRO, "bullet": True},
        {"text": "90,324 viviendas · 82 variables", "size": 12, "color": GRIS, "bullet": True},
        {"text": "Filtro: Nuevo León (clave 19)", "size": 12, "color": GRIS, "bullet": True},
        {"text": "3,767 registros iniciales", "size": 12, "color": GRIS, "bullet": True},
        {"text": "", "size": 6},
        {"text": "Variable etiqueta", "size": 15, "bold": True, "color": AZUL},
        {"text": "est_socio — 4 clases socioeconómicas:", "size": 12, "color": NEGRO, "bullet": True},
    ]
    add_mltext(slide, Inches(0.5), Inches(1.75), Inches(5.5), Inches(4.0), items_ctx)

    # Chips de estratos
    estratos = [
        ("Bajo  (9.8%)",       ROJO,    RGBColor(0xFF,0xE5,0xE5)),
        ("Medio bajo  (56.7%)",NARANJA,  RGBColor(0xFF,0xF3,0xD6)),
        ("Medio alto  (19.8%)",AZUL_MED, AZUL_CLAR),
        ("Alto  (13.8%)",      VERDE,    RGBColor(0xD6,0xF0,0xD6)),
    ]
    for i, (lbl, fg, bg) in enumerate(estratos):
        chip(slide, Inches(0.5), Inches(3.4) + i * Inches(0.62), Inches(5.4), Inches(0.5),
             lbl, bg=bg, fg=fg, size=12, bold=True)

    # Columna derecha: Hipotesis
    add_rect(slide, Inches(6.4), Inches(1.25), Inches(6.6), Inches(5.75), AZUL, border_rgb=AZUL)
    add_textbox(slide, Inches(6.6), Inches(1.45), Inches(6.2), Inches(0.5),
                "Hipótesis del proyecto", font_size=16, bold=True, color=BLANCO)

    hip_items = [
        {"text": "Parte 1 — Supervisado:", "size": 13, "bold": True, "color": AZUL_CLAR},
        {"text": "Las características físicas de la vivienda\npermiten predecir el estrato\nsocioeconómico con exactitud > 65%.",
         "size": 13, "color": BLANCO},
        {"text": "", "size": 8},
        {"text": "Parte 2 — No supervisado:", "size": 13, "bold": True, "color": AZUL_CLAR},
        {"text": "Las viviendas se agrupan naturalmente\nen clusters que reflejan niveles\ndiferenciados de infraestructura.",
         "size": 13, "color": BLANCO},
    ]
    add_mltext(slide, Inches(6.6), Inches(2.05), Inches(6.2), Inches(3.8), hip_items)

    # Resultado (parte inferior derecha)
    add_rect(slide, Inches(6.4), Inches(5.5), Inches(6.6), Inches(1.5), VERDE)
    add_mltext(slide, Inches(6.6), Inches(5.6), Inches(6.2), Inches(1.2), [
        {"text": "✓ Hipótesis confirmada en ambas partes",
         "size": 16, "bold": True, "color": BLANCO, "align": PP_ALIGN.CENTER},
        {"text": "Exactitud 65.1%  |  Pureza 0.61",
         "size": 13, "color": RGBColor(0xD6,0xF0,0xD6), "align": PP_ALIGN.CENTER},
    ])


def slide_03_seleccion(prs):
    """Diapositiva 3: Fases 1-2 — Identificacion y seleccion."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Fases 1–2: Identificación y selección de datos")

    # ¿Por que NL?
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(6.1), Inches(2.8), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(1.32), Inches(5.9), Inches(0.45),
                "¿Por qué Nuevo León?", font_size=14, bold=True, color=AZUL)
    razones_nl = [
        {"text": "3,767 registros — volumen adecuado para ML", "size": 12, "bullet": True},
        {"text": "Diversidad real en los 4 estratos (sin dominancia extrema)", "size": 12, "bullet": True},
        {"text": "Contrastes urbano-rurales para clustering", "size": 12, "bullet": True},
        {"text": "Veracruz descartado: 85% en estratos bajos,\nsolo 83 registros en estrato Alto", "size": 11,
         "color": ROJO, "bullet": True},
    ]
    add_mltext(slide, Inches(0.5), Inches(1.8), Inches(5.8), Inches(2.1), razones_nl)

    # ¿Por que est_socio?
    add_rect(slide, Inches(0.3), Inches(4.2), Inches(6.1), Inches(2.8), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(4.28), Inches(5.9), Inches(0.45),
                "¿Por qué est_socio como etiqueta?", font_size=14, bold=True, color=AZUL)
    razones_et = [
        {"text": "4 clases con distribución razonable", "size": 12, "bullet": True},
        {"text": "Pregunta con sentido práctico: ¿se puede inferir\nel estrato desde la infraestructura?", "size": 12, "bullet": True},
        {"text": "Clasificación interpretable y verificable", "size": 12, "bullet": True},
    ]
    add_mltext(slide, Inches(0.5), Inches(4.75), Inches(5.8), Inches(2.1), razones_et)

    # Los 5 atributos
    add_rect(slide, Inches(6.7), Inches(1.25), Inches(6.3), Inches(5.75), AZUL)
    add_textbox(slide, Inches(6.9), Inches(1.35), Inches(6.0), Inches(0.5),
                "Los 5 atributos seleccionados", font_size=15, bold=True, color=BLANCO)
    add_textbox(slide, Inches(6.9), Inches(1.78), Inches(6.0), Inches(0.4),
                "por correlación con est_socio y diversidad dimensional",
                font_size=11, color=AZUL_CLAR, italic=True)

    atributos = [
        ("mat_pisos",  "+0.52", "Calidad de materiales"),
        ("drenaje",    "−0.49", "Infraestructura sanitaria"),
        ("focos",      "+0.49", "Equipamiento eléctrico"),
        ("agua_ent",   "−0.40", "Acceso a agua"),
        ("num_cuarto", "+0.32", "Tamaño de la vivienda"),
    ]
    for i, (var, corr, dim) in enumerate(atributos):
        y = Inches(2.3) + i * Inches(0.88)
        add_rect(slide, Inches(7.0), y, Inches(5.8), Inches(0.78),
                 RGBColor(0x15, 0x38, 0x59))
        add_textbox(slide, Inches(7.1), y + Pt(4), Inches(2.0), Inches(0.35),
                    var, font_size=13, bold=True, color=AZUL_CLAR)
        add_textbox(slide, Inches(9.2), y + Pt(4), Inches(1.0), Inches(0.35),
                    corr, font_size=13, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        add_textbox(slide, Inches(10.3), y + Pt(4), Inches(2.4), Inches(0.35),
                    dim, font_size=11, color=RGBColor(0xC0,0xC8,0xD0), italic=True)

    add_textbox(slide, Inches(6.9), Inches(6.7), Inches(6.0), Inches(0.35),
                "Excluido: tam_loc (|r|=0.59) — contexto territorial, no física de vivienda",
                font_size=10, color=NARANJA, italic=True)


def slide_04_preprocesamiento(prs):
    """Diapositiva 4: Fases 3-4 — Preprocesamiento y transformacion."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Fases 3–4: Preprocesamiento y transformación")

    # Limpieza
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(6.0), Inches(3.1), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(1.32), Inches(5.8), Inches(0.45),
                "Limpieza del dataset", font_size=14, bold=True, color=AZUL)

    pasos = [
        ("3,767",  "registros iniciales (Nuevo León)"),
        ("−13",    "nulos en focos → eliminados"),
        ("−4",     "outliers (focos > 50: vals. 60, 60, 60, 99)"),
        ("3,750",  "registros finales → dataset limpio"),
    ]
    for i, (num, desc) in enumerate(pasos):
        y = Inches(1.82) + i * Inches(0.6)
        clr = VERDE if num == "3,750" else (ROJO if "−" in num else AZUL)
        add_textbox(slide, Inches(0.5), y, Inches(1.2), Inches(0.5),
                    num, font_size=18, bold=True, color=clr, align=PP_ALIGN.RIGHT)
        add_textbox(slide, Inches(1.8), y + Pt(2), Inches(4.4), Inches(0.45),
                    desc, font_size=12, color=NEGRO)

    # Decisiones de transformacion
    add_rect(slide, Inches(0.3), Inches(4.5), Inches(6.0), Inches(2.5), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(4.58), Inches(5.8), Inches(0.45),
                "Decisiones de transformación", font_size=14, bold=True, color=AZUL)

    dec_items = [
        {"text": "NO discretizar focos ni num_cuarto", "size": 12, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "Preserva información de magnitud (más focos = más equipado)", "size": 11, "color": GRIS},
        {"text": "NO one-hot encoding en variables ordinales", "size": 12, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "El orden natural de mat_pisos/agua_ent/drenaje es información real", "size": 11, "color": GRIS},
        {"text": "Train/test 80/20 estratificado por est_socio", "size": 12, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "3,000 entrenamiento · 750 prueba · distribución preservada", "size": 11, "color": GRIS},
    ]
    add_mltext(slide, Inches(0.5), Inches(5.1), Inches(5.7), Inches(1.8), dec_items)

    # Figura boxplots
    add_textbox(slide, Inches(6.5), Inches(1.25), Inches(6.6), Inches(0.45),
                "Distribución por estrato socioeconómico (post-limpieza)",
                font_size=12, bold=True, color=AZUL)
    add_figure(slide, "04-boxplots-por-estrato.png",
               Inches(6.5), Inches(1.75), width=Inches(6.55))
    add_textbox(slide, Inches(6.5), Inches(6.75), Inches(6.6), Inches(0.35),
                "Monotonía confirmada en todas las variables → validación de selección",
                font_size=10, color=GRIS, italic=True)


def slide_05_supervisado(prs):
    """Diapositiva 5: Fase 5 — Modelo supervisado."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Fase 5: Modelo supervisado — Clasificación")

    # Decisiones clave
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(5.7), Inches(3.5), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(1.32), Inches(5.5), Inches(0.45),
                "Decisiones clave", font_size=14, bold=True, color=AZUL)

    dec = [
        {"text": "Métrica principal: macro F1 (no accuracy)",
         "size": 13, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "56.7% de registros son 'Medio bajo' → accuracy engañosa.\n"
                 "Un modelo trivial obtiene 56.8% sin aprender nada.",
         "size": 11, "color": NEGRO},
        {"text": "", "size": 6},
        {"text": "Random Forest: class_weight='balanced'",
         "size": 13, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "Compensa el desbalance sin eliminar datos de clases minoritarias.",
         "size": 11, "color": NEGRO},
        {"text": "", "size": 6},
        {"text": "Optimización: GridSearchCV",
         "size": 13, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "864 combinaciones × 5-fold CV para RF  +  GB por separado.",
         "size": 11, "color": NEGRO},
    ]
    add_mltext(slide, Inches(0.5), Inches(1.82), Inches(5.4), Inches(2.8), dec)

    # Tabla de resultados
    add_rect(slide, Inches(0.3), Inches(4.85), Inches(5.7), Inches(2.15), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(4.93), Inches(5.5), Inches(0.4),
                "Resultados comparativos", font_size=14, bold=True, color=AZUL)
    add_pptx_table(slide,
        Inches(0.35), Inches(5.4), Inches(5.6), Inches(1.5),
        ["Modelo", "Exactitud", "Macro F1"],
        [
            ["Baseline trivial",             "56.8%", "0.181"],
            ["Random Forest optimizado",     "57.2%", "0.556"],
            ["Gradient Boosting optimizado", "65.1%", "0.548"],
        ],
        col_widths_pct=[0.52, 0.24, 0.24],
        font_size=11
    )

    # Figuras: matriz de confusion y feature importance
    add_textbox(slide, Inches(6.2), Inches(1.25), Inches(6.9), Inches(0.4),
                "Matriz de confusión  (Gradient Boosting)", font_size=12, bold=True, color=AZUL)
    add_figure(slide, "05-matriz-confusion.png", Inches(6.2), Inches(1.72), width=Inches(3.4))

    add_textbox(slide, Inches(9.75), Inches(1.25), Inches(3.35), Inches(0.4),
                "Importancia de características", font_size=12, bold=True, color=AZUL)
    add_figure(slide, "07-feature-importance.png", Inches(9.75), Inches(1.72), width=Inches(3.35))

    # Badge de hipotesis confirmada
    add_rect(slide, Inches(6.2), Inches(5.3), Inches(6.9), Inches(1.7), VERDE)
    add_mltext(slide, Inches(6.3), Inches(5.5), Inches(6.7), Inches(1.3), [
        {"text": "✓ Hipótesis CONFIRMADA", "size": 18, "bold": True,
         "color": BLANCO, "align": PP_ALIGN.CENTER},
        {"text": "Gradient Boosting: 65.1% exactitud  >  65% objetivo",
         "size": 13, "color": RGBColor(0xD0,0xF0,0xD0), "align": PP_ALIGN.CENTER},
    ])


def slide_06_kmeans_k(prs):
    """Diapositiva 6: Fase 6 — El problema de seleccionar K."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Fase 6: Clustering — El problema de seleccionar K")

    # Problema con K=2
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(6.2), Inches(2.7), RGBColor(0xFF,0xEE,0xEE))
    add_textbox(slide, Inches(0.45), Inches(1.32), Inches(6.0), Inches(0.45),
                "El problema: silueta favorece K=2", font_size=14, bold=True, color=ROJO)
    prob_items = [
        {"text": "K=2 maximiza el coeficiente de silueta en datos\nsocioeconómicos.", "size": 12},
        {"text": "Pero K=2 → 82% de registros en un solo cluster.", "size": 12, "bold": True, "color": ROJO},
        {"text": "Una partición trivial no aporta conocimiento.", "size": 12, "color": NEGRO},
        {"text": "", "size": 6},
        {"text": "¿Cómo evitarlo?", "size": 13, "bold": True, "color": NEGRO},
    ]
    add_mltext(slide, Inches(0.5), Inches(1.82), Inches(6.0), Inches(2.0), prob_items)

    # Solucion adoptada
    add_rect(slide, Inches(0.3), Inches(4.05), Inches(6.2), Inches(2.95), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(4.12), Inches(6.0), Inches(0.45),
                "Solución: criterio combinado de K", font_size=14, bold=True, color=VERDE)
    sol_items = [
        {"text": "Filtro 1: descartar K donde cluster dominante > 75%",
         "size": 12, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "Elimina particiones triviales", "size": 11, "color": GRIS},
        {"text": "Filtro 2: score combinado normalizado",
         "size": 12, "bold": True, "color": AZUL_MED, "bullet": True},
        {"text": "(silueta_norm + Calinski-Harabasz_norm) → maximizar",
         "size": 11, "color": GRIS},
        {"text": "Resultado: K=5 (silueta=0.42, C-H=2,031)",
         "size": 13, "bold": True, "color": VERDE, "bullet": True},
    ]
    add_mltext(slide, Inches(0.5), Inches(4.65), Inches(6.0), Inches(2.2), sol_items)

    # Figuras: codo y silueta
    add_textbox(slide, Inches(6.7), Inches(1.25), Inches(6.4), Inches(0.4),
                "Método del codo  y  coeficiente de silueta", font_size=13, bold=True, color=AZUL)
    add_figure(slide, "08-codo-kmeans.png",   Inches(6.7),  Inches(1.7), width=Inches(3.1))
    add_figure(slide, "09-silueta-kmeans.png", Inches(9.95), Inches(1.7), width=Inches(3.1))

    add_textbox(slide, Inches(6.7), Inches(4.5), Inches(6.4), Inches(0.4),
                "Proyección PCA de los clusters (K=5, varianza explicada: 71.1%)",
                font_size=13, bold=True, color=AZUL)
    add_figure(slide, "10-clusters-pca.png", Inches(6.7), Inches(4.95), width=Inches(6.4))


def slide_07_clusters(prs):
    """Diapositiva 7: Resultados del clustering — los 5 perfiles."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Fase 6: Resultados del clustering — Cinco perfiles de infraestructura")

    # Tabla de perfiles
    add_pptx_table(slide,
        Inches(0.3), Inches(1.25), Inches(7.3), Inches(3.2),
        ["Cluster", "Tamaño", "Perfil de infraestructura", "Estrato dominante"],
        [
            ["Muy básica",  "8.3%",  "Sin drenaje público, materiales precarios",    "54% Bajo"],
            ["Básica",      "9.8%",  "Servicios irregulares, pocos cuartos",          "69% Medio bajo"],
            ["Media",       "36.2%", "Agua y drenaje, materiales básicos",            "78% Medio bajo"],
            ["Elevada",     "34.7%", "Materiales buenos, todos los servicios",        "33% Medio alto"],
            ["Muy elevada", "10.9%", "focos=18, num_cuarto=6, alta calidad",          "52% Alto"],
        ],
        col_widths_pct=[0.15, 0.10, 0.44, 0.31],
        font_size=11
    )

    # Hallazgo clave
    add_rect(slide, Inches(0.3), Inches(4.55), Inches(7.3), Inches(2.45), RGBColor(0xFF,0xF3,0xD6))
    add_textbox(slide, Inches(0.45), Inches(4.62), Inches(7.1), Inches(0.45),
                "Hallazgo relevante: 'Medio bajo' no es monolítico",
                font_size=14, bold=True, color=NARANJA)
    hall_items = [
        {"text": "El estrato 'Medio bajo' (56.7% del total) abarca tres clusters distintos:", "size": 12},
        {"text": "Básica (69% MB)  ·  Media (78% MB)  ·  Elevada (parcial)", "size": 12,
         "bold": True, "color": AZUL_MED},
        {"text": "Esto significa que hay viviendas 'Medio bajo' sin drenaje público\n"
                 "y viviendas 'Medio bajo' con todos los servicios pero materiales básicos.",
         "size": 11, "color": NEGRO},
        {"text": "→ El clustering revela heterogeneidad que la clasificación no puede capturar.",
         "size": 12, "italic": True, "color": NARANJA},
    ]
    add_mltext(slide, Inches(0.5), Inches(5.1), Inches(7.0), Inches(1.8), hall_items)

    # Grafica de clusters vs estrato
    add_textbox(slide, Inches(7.8), Inches(1.25), Inches(5.3), Inches(0.4),
                "Distribución de estratos por cluster", font_size=13, bold=True, color=AZUL)
    add_figure(slide, "12-clusters-vs-estrato.png", Inches(7.8), Inches(1.7), width=Inches(5.3))

    # Metricas
    add_rect(slide, Inches(7.8), Inches(5.5), Inches(5.3), Inches(1.5), GRIS_CLAR)
    metricas = [
        ("Silueta",    "0.42", "✓ ≥ 0.30"),
        ("ARI",        "0.13", "⚠ (esperado: Medio bajo heterogéneo)"),
        ("Pureza",     "0.61", "✓ ≥ 0.60"),
    ]
    for i, (met, val, note) in enumerate(metricas):
        y = Inches(5.55) + i * Inches(0.45)
        add_textbox(slide, Inches(7.9), y, Inches(1.3), Inches(0.4),
                    met, font_size=11, bold=True, color=AZUL)
        add_textbox(slide, Inches(9.3), y, Inches(0.8), Inches(0.4),
                    val, font_size=13, bold=True, color=NEGRO, align=PP_ALIGN.CENTER)
        add_textbox(slide, Inches(10.15), y, Inches(2.8), Inches(0.4),
                    note, font_size=10, color=GRIS, italic=True)


def slide_08_conclusiones(prs):
    """Diapositiva 8: Conclusiones y decisiones clave."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BLANCO)
    slide_header(slide, "Conclusiones y decisiones que marcaron la diferencia")

    # Columna izquierda: decisiones clave
    add_rect(slide, Inches(0.3), Inches(1.25), Inches(6.2), Inches(5.75), GRIS_CLAR)
    add_textbox(slide, Inches(0.45), Inches(1.32), Inches(6.0), Inches(0.45),
                "Decisiones metodológicas clave", font_size=14, bold=True, color=AZUL)

    decisiones = [
        ("1", "Macro F1 como métrica principal",
         "Accuracy engañosa con 56.7% en 'Medio bajo'.\nMacro F1 evalúa el desempeño real por clase."),
        ("2", "class_weight='balanced' en Random Forest",
         "Penaliza errores en clases minoritarias\nsin descartar datos."),
        ("3", "K=2 descartado; K=5 seleccionado",
         "Silueta aislada → partición trivial (82%).\nCriterio combinado → resultado interpretable."),
        ("4", "Variables ordinales como numéricas",
         "Preserva el orden natural de las categorías.\nEvita pérdida de información de magnitud."),
    ]

    for i, (num, titulo, texto) in enumerate(decisiones):
        y = Inches(1.85) + i * Inches(1.25)
        chip(slide, Inches(0.4), y, Inches(0.45), Inches(0.45), num,
             bg=AZUL, fg=BLANCO, size=14, bold=True)
        add_textbox(slide, Inches(1.0), y, Inches(5.4), Inches(0.4),
                    titulo, font_size=12, bold=True, color=AZUL_MED)
        add_textbox(slide, Inches(1.0), y + Inches(0.42), Inches(5.4), Inches(0.75),
                    texto, font_size=11, color=NEGRO)

    # Columna derecha: resultados y hallazgo
    add_rect(slide, Inches(6.7), Inches(1.25), Inches(6.3), Inches(2.8), AZUL)
    add_textbox(slide, Inches(6.9), Inches(1.35), Inches(6.0), Inches(0.5),
                "Hipótesis — confirmada", font_size=15, bold=True, color=BLANCO)

    res = [
        {"text": "Supervisado (GB): 65.1% exactitud  >  65%  ✓",
         "size": 13, "bold": True, "color": RGBColor(0xA0,0xFF,0xA0)},
        {"text": "No supervisado: K=5, pureza=0.61  ≥  0.60  ✓",
         "size": 13, "bold": True, "color": RGBColor(0xA0,0xFF,0xA0)},
        {"text": "", "size": 8},
        {"text": "Random Forest: macro F1=0.556, balanced acc=0.632",
         "size": 11, "color": AZUL_CLAR},
        {"text": "(Mejor para clases minoritarias que GB)",
         "size": 10, "color": AZUL_CLAR, "italic": True},
    ]
    add_mltext(slide, Inches(6.9), Inches(1.9), Inches(6.0), Inches(2.0), res)

    # Hallazgo principal
    add_rect(slide, Inches(6.7), Inches(4.15), Inches(6.3), Inches(2.85), RGBColor(0xFF,0xF3,0xD6))
    add_textbox(slide, Inches(6.9), Inches(4.22), Inches(6.0), Inches(0.5),
                "Hallazgo más significativo", font_size=14, bold=True, color=NARANJA)

    hall = [
        {"text": "El estrato 'Medio bajo' no es monolítico.",
         "size": 13, "bold": True, "color": NEGRO},
        {"text": "Contiene viviendas con niveles de infraestructura\nradicalmente distintos — 3 subgrupos identificados.",
         "size": 12, "color": NEGRO},
        {"text": "", "size": 6},
        {"text": "→ El clustering complementa la clasificación\n"
                 "revelando heterogeneidades que la etiqueta\nsocioeconómica no captura.",
         "size": 12, "color": NARANJA, "italic": True},
    ]
    add_mltext(slide, Inches(6.9), Inches(4.8), Inches(6.0), Inches(2.0), hall)


# ══════════════════════════════════════════════════════════════════════════════
# Main
# ══════════════════════════════════════════════════════════════════════════════

def build_pptx():
    prs = Presentation()
    prs.slide_width  = SW
    prs.slide_height = SH

    slide_01_portada(prs)
    slide_02_contexto(prs)
    slide_03_seleccion(prs)
    slide_04_preprocesamiento(prs)
    slide_05_supervisado(prs)
    slide_06_kmeans_k(prs)
    slide_07_clusters(prs)
    slide_08_conclusiones(prs)

    prs.save(OUT_PPTX)
    print(f"Presentacion guardada: {OUT_PPTX}")


if __name__ == "__main__":
    build_pptx()
