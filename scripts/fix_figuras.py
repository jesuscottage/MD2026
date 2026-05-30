#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Regenera las figuras con problemas de visualizacion:
  04 - boxplots por estrato (layout 2x3 en vez de 1x5)
  10 - scatter PCA         (corrige etiqueta cluster 4)
  11 - perfil de clusters  (layout 2x3, nombres de cluster)
  12 - barras apiladas     (corrige etiqueta cluster 4)
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

BASE      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE, 'data', 'processed', 'viviendas_nl_limpio.csv')
FIG_PATH  = os.path.join(BASE, 'results', 'figures')

df = pd.read_csv(DATA_PATH)
atributos = ['mat_pisos', 'num_cuarto', 'agua_ent', 'drenaje', 'focos']
nombres_ejes = {
    'mat_pisos':  'Material de pisos',
    'num_cuarto': 'Num. de cuartos',
    'agua_ent':   'Agua entubada',
    'drenaje':    'Drenaje',
    'focos':      'Focos',
}
COLORES_CLUSTER  = ['#2196F3', '#4CAF50', '#FF9800', '#F44336', '#9C27B0']
COLORES_ESTRATO  = {'Bajo': '#F44336', 'Medio bajo': '#FF9800',
                     'Medio alto': '#4CAF50', 'Alto': '#2196F3'}
NOMBRES_ESTRATO  = {1: 'Bajo', 2: 'Medio bajo', 3: 'Medio alto', 4: 'Alto'}
ETIQUETAS_LISTA  = ['Muy basica', 'Basica', 'Media', 'Elevada', 'Muy elevada']

# ---------------------------------------------------------------------------
# Fig 04: boxplots por estrato — layout 2 filas × 3 columnas
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(2, 3, figsize=(14, 9))
axes_flat = axes.flatten()

colores_box = ['#F44336', '#FF9800', '#4CAF50', '#2196F3']
etiq_estrato = ['Bajo', 'M.Bajo', 'M.Alto', 'Alto']

for i, attr in enumerate(atributos):
    ax = axes_flat[i]
    datos = [df[df['est_socio'] == e][attr].values for e in [1, 2, 3, 4]]
    bp = ax.boxplot(datos, labels=etiq_estrato, patch_artist=True,
                    medianprops={'color': 'black', 'linewidth': 1.5},
                    flierprops={'marker': 'o', 'markersize': 4, 'alpha': 0.5})
    for patch, color in zip(bp['boxes'], colores_box):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_title(nombres_ejes[attr], fontsize=12, fontweight='bold', pad=8)
    ax.set_xlabel('Estrato socioeconomico', fontsize=10)
    ax.grid(True, alpha=0.3, axis='y')
    ax.tick_params(labelsize=10)

axes_flat[5].axis('off')
plt.suptitle('Distribucion de atributos por estrato socioeconomico',
             fontsize=14, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '04-boxplots-por-estrato.png'),
            dpi=150, bbox_inches='tight')
plt.close()
print("Figura 04 regenerada")

# ---------------------------------------------------------------------------
# K-Means K=5 (mismos parametros que run_no_supervisado.py)
# ---------------------------------------------------------------------------
X        = df[atributos].copy()
scaler   = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
labels = kmeans.fit_predict(X_scaled)

df_clusters = df.copy()
df_clusters['cluster']        = labels
df_clusters['estrato_nombre'] = df_clusters['est_socio'].map(NOMBRES_ESTRATO)

centroides_orig = scaler.inverse_transform(kmeans.cluster_centers_)
df_centroides   = pd.DataFrame(centroides_orig, columns=atributos)

df_centroides['score_infra'] = (
    df_centroides['mat_pisos'] +
    df_centroides['num_cuarto'] * 0.5 +
    (4 - df_centroides['agua_ent']) +
    (6 - df_centroides['drenaje']) +
    df_centroides['focos'] * 0.3
)

# Asignacion robusta sin rank() para evitar empates
sorted_idx         = df_centroides['score_infra'].sort_values().index.tolist()
etiqueta_por_cluster = {c: ETIQUETAS_LISTA[i] for i, c in enumerate(sorted_idx)}

print("Etiquetas de infraestructura:")
for c, etiq in sorted(etiqueta_por_cluster.items()):
    print(f"  Cluster {c}: {etiq}  (score={df_centroides.loc[c, 'score_infra']:.2f})")

# ---------------------------------------------------------------------------
# Fig 10: scatter PCA — corrige etiqueta cluster 4
# ---------------------------------------------------------------------------
pca     = PCA(n_components=2, random_state=42)
X_pca   = pca.fit_transform(X_scaled)
varianza = pca.explained_variance_ratio_

fig, ax = plt.subplots(figsize=(9, 6))
for c in range(5):
    mask = labels == c
    etiq = etiqueta_por_cluster[c]
    ax.scatter(X_pca[mask, 0], X_pca[mask, 1],
               c=COLORES_CLUSTER[c], label=f'Cluster {c} ({etiq})',
               alpha=0.5, s=20, edgecolors='none')

centroides_pca = pca.transform(kmeans.cluster_centers_)
ax.scatter(centroides_pca[:, 0], centroides_pca[:, 1],
           c='black', marker='X', s=200, zorder=5, label='Centroides')

ax.set_xlabel(f'Componente Principal 1 ({varianza[0]*100:.1f}% varianza)', fontsize=11)
ax.set_ylabel(f'Componente Principal 2 ({varianza[1]*100:.1f}% varianza)', fontsize=11)
ax.set_title('Clusters K-Means (K=5) — Proyeccion PCA', fontsize=13)
ax.legend(markerscale=2, fontsize=9)
ax.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '10-clusters-pca.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Figura 10 regenerada")

# ---------------------------------------------------------------------------
# Fig 11: boxplots por cluster — layout 2×3, nombres de cluster
# ---------------------------------------------------------------------------
orden_clusters = sorted_idx   # de menor a mayor infraestructura
xtick_labels   = [etiqueta_por_cluster[c].replace(' ', '\n') for c in orden_clusters]

fig, axes = plt.subplots(2, 3, figsize=(14, 9))
axes_flat = axes.flatten()

for i, attr in enumerate(atributos):
    ax = axes_flat[i]
    datos = [df_clusters[df_clusters['cluster'] == c][attr].values
             for c in orden_clusters]
    bp = ax.boxplot(datos, labels=xtick_labels, patch_artist=True,
                    medianprops={'color': 'black', 'linewidth': 1.5},
                    flierprops={'marker': 'o', 'markersize': 4, 'alpha': 0.4})
    for patch, c in zip(bp['boxes'], orden_clusters):
        patch.set_facecolor(COLORES_CLUSTER[c])
        patch.set_alpha(0.7)
    ax.set_title(nombres_ejes[attr], fontsize=12, fontweight='bold', pad=8)
    ax.tick_params(axis='x', labelsize=9)
    ax.grid(True, alpha=0.3, axis='y')

axes_flat[5].axis('off')
plt.suptitle('Distribucion de variables por grupo de infraestructura',
             fontsize=14, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '11-perfil-clusters.png'),
            dpi=150, bbox_inches='tight')
plt.close()
print("Figura 11 regenerada")

# ---------------------------------------------------------------------------
# Fig 12: barras apiladas — corrige etiqueta cluster 4
# ---------------------------------------------------------------------------
orden_estratos = ['Bajo', 'Medio bajo', 'Medio alto', 'Alto']

contingencia_pct = pd.crosstab(
    df_clusters['cluster'],
    df_clusters['estrato_nombre'],
    normalize='index'
).round(3) * 100

cols_presentes = [c for c in orden_estratos if c in contingencia_pct.columns]
df_plot        = contingencia_pct[cols_presentes]

fig, ax = plt.subplots(figsize=(9, 5))
bottom      = np.zeros(5)
clusters_idx = list(range(5))

for estrato in cols_presentes:
    vals = df_plot[estrato].values
    ax.bar(clusters_idx, vals, bottom=bottom,
           label=estrato, color=COLORES_ESTRATO[estrato], alpha=0.85)
    bottom += vals

etiquetas_eje = [f"Cluster {c}\n({etiqueta_por_cluster[c]})"
                 for c in clusters_idx]
ax.set_xticks(clusters_idx)
ax.set_xticklabels(etiquetas_eje, fontsize=10)
ax.set_xlabel('Grupo de infraestructura', fontsize=12)
ax.set_ylabel('Distribucion del estrato (% por grupo)', fontsize=12)
ax.set_title('Distribucion de estratos socioeconomicos por grupo de infraestructura',
             fontsize=13)
ax.legend(loc='upper right', bbox_to_anchor=(1.27, 1))
ax.set_ylim(0, 105)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '12-clusters-vs-estrato.png'),
            dpi=150, bbox_inches='tight')
plt.close()
print("Figura 12 regenerada")

print("\nTodas las figuras regeneradas correctamente.")
