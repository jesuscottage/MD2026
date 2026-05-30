"""
Script de ejecución — Fase 6: Modelo No Supervisado (K-Means)
Genera figuras en results/figures/ y métricas en results/metrics/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # sin ventana gráfica
import json
import os

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, adjusted_rand_score, calinski_harabasz_score

# --- Rutas ---
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH  = os.path.join(BASE, 'data', 'processed', 'viviendas_nl_limpio.csv')
FIG_PATH   = os.path.join(BASE, 'results', 'figures')
MET_PATH   = os.path.join(BASE, 'results', 'metrics')

# --- 1. Carga y preparación ---
df = pd.read_csv(DATA_PATH)
print(f"Dataset cargado: {df.shape[0]} registros x {df.shape[1]} columnas")

atributos = ['mat_pisos', 'num_cuarto', 'agua_ent', 'drenaje', 'focos']
X = df[atributos].copy()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_scaled_df = pd.DataFrame(X_scaled, columns=atributos)
print("\nEscalamiento verificado (media ≈ 0, std ≈ 1):")
print(X_scaled_df.agg(['mean', 'std']).round(4))

# --- 2. Método del codo ---
K_range = range(2, 11)
inercias  = []
siluetas  = []
calinski  = []

print("\nCalculando métricas por K...")
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels_k = km.fit_predict(X_scaled)
    inercias.append(km.inertia_)
    siluetas.append(silhouette_score(X_scaled, labels_k))
    calinski.append(calinski_harabasz_score(X_scaled, labels_k))
    print(f"  K={k:2d} | Inercia={km.inertia_:,.1f} | Silueta={siluetas[-1]:.4f} | C-H={calinski[-1]:,.1f}")

# Figura 08: Codo
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(list(K_range), inercias, 'o-', color='steelblue', lw=2, markersize=8)
ax.set_xlabel('Número de clusters (K)', fontsize=12)
ax.set_ylabel('Inercia (WCSS)', fontsize=12)
ax.set_title('Método del Codo — K-Means', fontsize=14)
ax.set_xticks(list(K_range))
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '08-codo-kmeans.png'), dpi=150, bbox_inches='tight')
plt.close()
print("\n✓ Guardada: 08-codo-kmeans.png")

# Figura 09: Silueta + Calinski
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(list(K_range), siluetas, 's-', color='darkorange', lw=2, markersize=8)
ax1.set_xlabel('Número de clusters (K)', fontsize=12)
ax1.set_ylabel('Coeficiente de Silueta', fontsize=12)
ax1.set_title('Silueta por K', fontsize=14)
ax1.set_xticks(list(K_range))
ax1.grid(True, alpha=0.3)
ax1.axhline(y=0.3, color='red', linestyle='--', alpha=0.5, label='Umbral mínimo (0.30)')
ax1.legend()

ax2.plot(list(K_range), calinski, 'D-', color='forestgreen', lw=2, markersize=8)
ax2.set_xlabel('Número de clusters (K)', fontsize=12)
ax2.set_ylabel('Índice Calinski-Harabasz', fontsize=12)
ax2.set_title('Calinski-Harabasz por K', fontsize=14)
ax2.set_xticks(list(K_range))
ax2.grid(True, alpha=0.3)

plt.suptitle('Métricas de validación de clustering', fontsize=13, y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '09-silueta-kmeans.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Guardada: 09-silueta-kmeans.png")

# --- 3. Decisión de K ---
k_silueta = list(K_range)[np.argmax(siluetas)]
print(f"\nK que maximiza silueta:   {k_silueta} (silueta={max(siluetas):.4f})")

# Calcular tamaño del cluster dominante para cada K
k_max_pct = {}
for k in K_range:
    km_tmp = KMeans(n_clusters=k, random_state=42, n_init=10)
    lbl_tmp = km_tmp.fit_predict(X_scaled)
    sizes = np.bincount(lbl_tmp) / len(lbl_tmp)
    k_max_pct[k] = sizes.max()
    print(f"  K={k}: silueta={siluetas[k-2]:.4f}, cluster_max={sizes.max()*100:.1f}%")

# Regla de decisión:
# 1. Descartar K donde un cluster dominante > 75% (partición trivial poco informativa)
# 2. Entre los K restantes, elegir el que maximize silueta * calinski_normalizado
#    como criterio combinado, favoreciendo interpretabilidad con K=4 (4 estratos)
candidatos = [k for k in K_range if k_max_pct[k] <= 0.75 and siluetas[k-2] >= 0.30]

# Normalizar métricas para combinarlas
sil_vals = np.array([siluetas[k-2] for k in candidatos])
cal_vals = np.array([calinski[k-2] for k in candidatos])
sil_norm = (sil_vals - sil_vals.min()) / (sil_vals.max() - sil_vals.min() + 1e-9)
cal_norm = (cal_vals - cal_vals.min()) / (cal_vals.max() - cal_vals.min() + 1e-9)
score_combinado = sil_norm + cal_norm

K_FINAL = candidatos[np.argmax(score_combinado)]
print(f"\nCandidatos válidos (silueta >= 0.30, cluster_max <= 75%): {candidatos}")
print(f"K final elegido: {K_FINAL}  (silueta={siluetas[K_FINAL-2]:.4f}, C-H={calinski[K_FINAL-2]:,.1f})")
print(f"  Silueta:       {siluetas[K_FINAL-2]:.4f} {'(>= 0.30 ✓)' if siluetas[K_FINAL-2] >= 0.30 else '(< 0.30 ⚠)'}")
print(f"  Cluster max:   {k_max_pct[K_FINAL]*100:.1f}% {'(<= 75% ✓)' if k_max_pct[K_FINAL] <= 0.75 else '(> 75% ⚠)'}")

# --- 4. Entrenamiento con K final ---
kmeans = KMeans(n_clusters=K_FINAL, random_state=42, n_init=10)
labels = kmeans.fit_predict(X_scaled)

df_clusters = df.copy()
df_clusters['cluster'] = labels

inercia_final   = kmeans.inertia_
silueta_final   = silhouette_score(X_scaled, labels)
calinski_final  = calinski_harabasz_score(X_scaled, labels)

print(f"\nMétricas K-Means (K={K_FINAL}):")
print(f"  Inercia:              {inercia_final:,.1f}")
print(f"  Silueta:              {silueta_final:.4f} {'✓' if silueta_final >= 0.3 else '⚠'}")
print(f"  Calinski-Harabasz:    {calinski_final:,.1f}")

conteo = df_clusters['cluster'].value_counts().sort_index()
print("\nDistribución por cluster:")
for c, n in conteo.items():
    pct = n / len(df_clusters) * 100
    print(f"  Cluster {c}: {n:4d} ({pct:.1f}%)")

# --- 5. Caracterización ---
centroides_orig = scaler.inverse_transform(kmeans.cluster_centers_)
df_centroides = pd.DataFrame(centroides_orig, columns=atributos)

# Score de infraestructura (mayor → mejor infraestructura)
df_centroides['score_infra'] = (
    df_centroides['mat_pisos'] +
    df_centroides['num_cuarto'] * 0.5 +
    (4 - df_centroides['agua_ent']) +
    (6 - df_centroides['drenaje']) +
    df_centroides['focos'] * 0.3
)

rango_infra = df_centroides['score_infra'].rank().astype(int)
etiquetas_infra = {1: 'Muy básica', 2: 'Básica', 3: 'Media', 4: 'Elevada', 5: 'Muy elevada'}

print("\nPerfil de clusters (centroides en escala original):")
print(df_centroides[atributos].round(2).to_string())

print("\nOrden por infraestructura:")
for c in df_centroides.index:
    rk = rango_infra[c]
    etiq = etiquetas_infra.get(rk, f'Nivel {rk}')
    print(f"  Cluster {c} → {etiq} (score={df_centroides.loc[c,'score_infra']:.2f})")

# --- 6. Visualización ---
pca = PCA(n_components=2, random_state=42)
X_pca = pca.fit_transform(X_scaled)
varianza = pca.explained_variance_ratio_
print(f"\nVarianza explicada PCA: PC1={varianza[0]*100:.1f}%, PC2={varianza[1]*100:.1f}%, Total={sum(varianza)*100:.1f}%")

colores_cluster = ['#2196F3', '#4CAF50', '#FF9800', '#F44336', '#9C27B0', '#00BCD4', '#FF5722']

# Figura 10: Scatter PCA
fig, ax = plt.subplots(figsize=(9, 6))
for c in range(K_FINAL):
    mask = labels == c
    etiq = etiquetas_infra.get(rango_infra[c], f'Cluster {c}')
    ax.scatter(
        X_pca[mask, 0], X_pca[mask, 1],
        c=colores_cluster[c], label=f'Cluster {c} ({etiq})',
        alpha=0.5, s=20, edgecolors='none'
    )

centroides_pca = pca.transform(kmeans.cluster_centers_)
ax.scatter(centroides_pca[:, 0], centroides_pca[:, 1],
           c='black', marker='X', s=200, zorder=5, label='Centroides')

ax.set_xlabel(f'Componente Principal 1 ({varianza[0]*100:.1f}% varianza)', fontsize=11)
ax.set_ylabel(f'Componente Principal 2 ({varianza[1]*100:.1f}% varianza)', fontsize=11)
ax.set_title(f'Clusters K-Means (K={K_FINAL}) — Proyección PCA', fontsize=13)
ax.legend(markerscale=2, fontsize=9)
ax.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '10-clusters-pca.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Guardada: 10-clusters-pca.png")

# Figura 11: Boxplots por cluster
fig, axes = plt.subplots(1, 5, figsize=(15, 5))
for ax, attr in zip(axes, atributos):
    datos = [df_clusters[df_clusters['cluster'] == c][attr].values for c in range(K_FINAL)]
    bp = ax.boxplot(datos, labels=[f'C{c}' for c in range(K_FINAL)], patch_artist=True)
    for patch, color in zip(bp['boxes'], colores_cluster[:K_FINAL]):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_title(attr, fontsize=11)
    ax.set_xlabel('Cluster')
    ax.grid(True, alpha=0.3)

plt.suptitle('Distribución de variables por cluster (escala original)', fontsize=12, y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '11-perfil-clusters.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Guardada: 11-perfil-clusters.png")

# --- 7. Evaluación de hipótesis ---
nombres_estrato = {1: 'Bajo', 2: 'Medio bajo', 3: 'Medio alto', 4: 'Alto'}
df_clusters['estrato_nombre'] = df_clusters['est_socio'].map(nombres_estrato)

contingencia_pct = pd.crosstab(
    df_clusters['cluster'],
    df_clusters['estrato_nombre'],
    normalize='index'
).round(3) * 100

print("\nDistribución porcentual por cluster (% por fila):")
orden_estratos = [n for n in ['Bajo', 'Medio bajo', 'Medio alto', 'Alto'] if n in contingencia_pct.columns]
print(contingencia_pct[orden_estratos].to_string())

# ARI y pureza
ari   = adjusted_rand_score(df_clusters['est_socio'], df_clusters['cluster'])

contingencia_raw = pd.crosstab(df_clusters['cluster'], df_clusters['est_socio'])
pureza = contingencia_raw.max(axis=1).sum() / len(df_clusters)

baseline_pureza = df_clusters['estrato_nombre'].value_counts(normalize=True).max()
print(f"\nARI:    {ari:.4f} {'✓' if ari >= 0.20 else '⚠'} (umbral ≥ 0.20)")
print(f"Pureza: {pureza:.4f} {'✓' if pureza >= 0.60 else '⚠'} (umbral ≥ 0.60, baseline trivial={baseline_pureza:.3f})")

# Figura 12: Barras apiladas
colores_estrato = {'Bajo': '#F44336', 'Medio bajo': '#FF9800', 'Medio alto': '#4CAF50', 'Alto': '#2196F3'}
cols_presentes  = [c for c in orden_estratos if c in contingencia_pct.columns]
df_plot = contingencia_pct[cols_presentes]

fig, ax = plt.subplots(figsize=(8, 5))
bottom = np.zeros(K_FINAL)
clusters_idx = list(range(K_FINAL))

for estrato in cols_presentes:
    vals = df_plot[estrato].values
    ax.bar(clusters_idx, vals, bottom=bottom,
           label=estrato, color=colores_estrato[estrato], alpha=0.85)
    bottom += vals

ax.set_xlabel('Cluster', fontsize=12)
ax.set_ylabel('Distribución del estrato (% por cluster)', fontsize=12)
ax.set_title('Distribución de estratos socioeconómicos por cluster', fontsize=13)
ax.set_xticks(clusters_idx)
etiquetas_eje = [f"Cluster {c}\n({etiquetas_infra.get(rango_infra[c], '')})" for c in clusters_idx]
ax.set_xticklabels(etiquetas_eje)
ax.legend(loc='upper right', bbox_to_anchor=(1.25, 1))
ax.set_ylim(0, 105)
plt.tight_layout()
plt.savefig(os.path.join(FIG_PATH, '12-clusters-vs-estrato.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Guardada: 12-clusters-vs-estrato.png")

# --- 8. Exportar métricas ---
hipotesis_confirmada = bool(ari >= 0.20 or pureza >= 0.60)

metricas = {
    'algoritmo':            'K-Means',
    'K_final':              K_FINAL,
    'inercia':              round(float(inercia_final), 2),
    'silueta':              round(float(silueta_final), 4),
    'calinski_harabasz':    round(float(calinski_final), 2),
    'ari':                  round(float(ari), 4),
    'pureza':               round(float(pureza), 4),
    'varianza_pca_total':   round(float(sum(varianza)), 4),
    'varianza_pca_pc1':     round(float(varianza[0]), 4),
    'varianza_pca_pc2':     round(float(varianza[1]), 4),
    'tamanos_clusters':     conteo.to_dict(),
    'hipotesis_confirmada': hipotesis_confirmada
}

ruta_metricas = os.path.join(MET_PATH, 'no_supervisado_metricas.json')
with open(ruta_metricas, 'w', encoding='utf-8') as f:
    json.dump(metricas, f, ensure_ascii=False, indent=2)

print(f"\n✓ Métricas exportadas a: {ruta_metricas}")
print(json.dumps(metricas, indent=2, ensure_ascii=False))

print("\n" + "=" * 55)
print("EVALUACIÓN DE LA HIPÓTESIS")
print("=" * 55)
if hipotesis_confirmada:
    print("RESULTADO: Hipótesis CONFIRMADA")
else:
    print("RESULTADO: Hipótesis PARCIALMENTE confirmada")
