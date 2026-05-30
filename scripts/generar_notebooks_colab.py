#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera versiones Google Colab de los notebooks del proyecto.
Copia cada notebook a docs/entregables/, agrega celda de setup de Colab
y corrige las rutas de datos y figuras.
"""
import json
import os
import copy

BASE            = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOKS_DIR   = os.path.join(BASE, 'notebooks')
ENTREGABLES_DIR = os.path.join(BASE, 'docs', 'entregables')

# Celda de configuracion de Colab (se inserta como primera celda de cada notebook)
SETUP_CELL = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {"id": "colab-setup"},
    "outputs": [],
    "source": [
        "# ─── Configuracion Google Colab ─────────────────────────────────────────\n",
        "# Las librerias requeridas ya vienen preinstaladas en Colab.\n",
        "# Solo se asegura que las versiones sean compatibles.\n",
        "!pip install pandas numpy matplotlib seaborn scikit-learn -q\n",
        "\n",
        "# Crear carpeta de salida para figuras\n",
        "!mkdir -p /content/figures\n",
        "\n",
        "# Montar Google Drive\n",
        "# (antes de ejecutar: subir el CSV a tu Google Drive)\n",
        "from google.colab import drive\n",
        "drive.mount('/content/drive')\n",
        "\n",
        "print('Listo. Ahora ejecuta las celdas siguientes en orden.')"
    ]
}

MARKDOWN_INSTRUCCIONES = {
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### Instrucciones para Google Colab\n",
        "\n",
        "1. **Sube el archivo CSV** a tu Google Drive (raiz de 'Mi unidad').\n",
        "2. **Ejecuta la celda de configuracion** (la primera celda de codigo) — te pedira autorizar el acceso a Drive.\n",
        "3. **Ejecuta las celdas en orden** de arriba hacia abajo.\n",
        "4. Las figuras se guardaran en `/content/figures/`; puedes descargarlas con `files.download`.\n"
    ]
}


def convert_notebook(input_path, output_path,
                     data_replacements: list,
                     fig_path_old: str,
                     fig_path_new: str,
                     titulo_colab: str):
    """
    Lee un notebook, inserta celdas de configuracion Colab y corrige rutas.

    data_replacements: lista de (ruta_vieja, ruta_nueva) para celdas de carga de datos
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    nb_colab = copy.deepcopy(nb)

    # Limpiar outputs de todas las celdas (entrega limpia)
    for cell in nb_colab['cells']:
        if cell['cell_type'] == 'code':
            cell['outputs'] = []
            cell['execution_count'] = None

    # Corregir rutas de datos y figuras en celdas de codigo
    for cell in nb_colab['cells']:
        if cell['cell_type'] == 'code':
            source = cell['source']
            if isinstance(source, list):
                new_source = []
                for line in source:
                    for old, new in data_replacements:
                        line = line.replace(old, new)
                    line = line.replace(fig_path_old, fig_path_new)
                    new_source.append(line)
                cell['source'] = new_source
            else:
                for old, new in data_replacements:
                    source = source.replace(old, new)
                source = source.replace(fig_path_old, fig_path_new)
                cell['source'] = source

    # Actualizar el titulo del notebook en la primera celda markdown
    if nb_colab['cells'] and nb_colab['cells'][0]['cell_type'] == 'markdown':
        src = nb_colab['cells'][0]['source']
        if isinstance(src, list):
            nb_colab['cells'][0]['source'][0] = f"# {titulo_colab}\n"
        else:
            nb_colab['cells'][0]['source'] = f"# {titulo_colab}\n" + '\n'.join(src.split('\n')[1:])

    # Insertar instrucciones y celda de setup al principio
    nb_colab['cells'].insert(0, SETUP_CELL)
    nb_colab['cells'].insert(0, MARKDOWN_INSTRUCCIONES)

    # Metadatos de Colab
    if 'metadata' not in nb_colab:
        nb_colab['metadata'] = {}
    nb_colab['metadata']['colab'] = {
        "name": os.path.basename(output_path),
        "provenance": []
    }
    nb_colab['metadata']['kernelspec'] = {
        "display_name": "Python 3",
        "name": "python3"
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(nb_colab, f, ensure_ascii=False, indent=1)

    print(f"OK  {os.path.basename(output_path)}")


# ---------------------------------------------------------------------------
# 1. Notebook de preprocesamiento
# ---------------------------------------------------------------------------
convert_notebook(
    input_path  = os.path.join(NOTEBOOKS_DIR, 'exploracion', '02-preprocesamiento.ipynb'),
    output_path = os.path.join(ENTREGABLES_DIR, '01-preprocesamiento.ipynb'),
    data_replacements = [
        ('../../data/raw/viviendas.csv',
         '/content/drive/MyDrive/viviendas.csv'),
        ("'../../data/processed/viviendas_nl_limpio.csv'",
         "'/content/drive/MyDrive/viviendas_nl_limpio.csv'"),
        ('../../data/processed/viviendas_nl_limpio.csv',
         '/content/drive/MyDrive/viviendas_nl_limpio.csv'),
    ],
    fig_path_old = '../../results/figures/',
    fig_path_new = '/content/figures/',
    titulo_colab = 'Mineria de Datos 2026-2 — Preprocesamiento y Limpieza'
)

# ---------------------------------------------------------------------------
# 2. Notebook modelo supervisado
# ---------------------------------------------------------------------------
convert_notebook(
    input_path  = os.path.join(NOTEBOOKS_DIR, 'supervisado', '04-modelo-supervisado.ipynb'),
    output_path = os.path.join(ENTREGABLES_DIR, '02-modelo-supervisado.ipynb'),
    data_replacements = [
        ('../../data/processed/viviendas_nl_limpio.csv',
         '/content/drive/MyDrive/viviendas_nl_limpio.csv'),
    ],
    fig_path_old = '../../results/figures/',
    fig_path_new = '/content/figures/',
    titulo_colab = 'Mineria de Datos 2026-2 — Modelo Supervisado (Clasificacion)'
)

# ---------------------------------------------------------------------------
# 3. Notebook modelo no supervisado
# ---------------------------------------------------------------------------
convert_notebook(
    input_path  = os.path.join(NOTEBOOKS_DIR, 'no-supervisado', '05-modelo-no-supervisado.ipynb'),
    output_path = os.path.join(ENTREGABLES_DIR, '03-modelo-no-supervisado.ipynb'),
    data_replacements = [
        ('../../data/processed/viviendas_nl_limpio.csv',
         '/content/drive/MyDrive/viviendas_nl_limpio.csv'),
    ],
    fig_path_old = '../../results/figures/',
    fig_path_new = '/content/figures/',
    titulo_colab = 'Mineria de Datos 2026-2 — Modelo No Supervisado (Clustering K-Means)'
)

print("\nNotebooks Colab generados en docs/entregables/")
