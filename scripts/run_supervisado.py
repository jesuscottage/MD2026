"""Script para ejecutar el pipeline completo del modelo supervisado."""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (classification_report, confusion_matrix, ConfusionMatrixDisplay,
                             roc_curve, auc, balanced_accuracy_score, f1_score)
from sklearn.preprocessing import label_binarize
import json
import warnings
warnings.filterwarnings('ignore')

# --- Carga ---
df = pd.read_csv('data/processed/viviendas_nl_limpio.csv')
print(f'Dataset: {df.shape[0]} x {df.shape[1]}')

atributos = ['mat_pisos', 'num_cuarto', 'agua_ent', 'drenaje', 'focos']
X = df[atributos]
y = df['est_socio']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
print(f'Train: {len(X_train)}, Test: {len(X_test)}')

# ===== BASELINE =====
dummy = DummyClassifier(strategy='most_frequent', random_state=42)
dummy.fit(X_train, y_train)
y_pred_dummy = dummy.predict(X_test)
acc_dummy = dummy.score(X_test, y_test)
f1_dummy = f1_score(y_test, y_pred_dummy, average='macro')
ba_dummy = balanced_accuracy_score(y_test, y_pred_dummy)
print(f'\n--- BASELINE ---')
print(f'Accuracy: {acc_dummy:.4f}, Macro F1: {f1_dummy:.4f}, Balanced Acc: {ba_dummy:.4f}')

# ===== RF BASE =====
rf_base = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42)
rf_base.fit(X_train, y_train)
y_pred_rf1 = rf_base.predict(X_test)
acc_rf1 = rf_base.score(X_test, y_test)
f1_rf1 = f1_score(y_test, y_pred_rf1, average='macro')
ba_rf1 = balanced_accuracy_score(y_test, y_pred_rf1)
print(f'\n--- RF BASE ---')
print(f'Accuracy: {acc_rf1:.4f} ({acc_rf1*100:.1f}%), Macro F1: {f1_rf1:.4f}, Balanced Acc: {ba_rf1:.4f}')
print(classification_report(y_test, y_pred_rf1, target_names=['Bajo', 'Medio bajo', 'Medio alto', 'Alto']))

# ===== RF GRIDSEARCH =====
print('--- RF GRIDSEARCH ---')
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [5, 10, 15, None],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': [2, 3, 4, None],
    'class_weight': ['balanced', 'balanced_subsample']
}
grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42), param_grid, cv=cv,
    scoring='f1_macro', n_jobs=-1, verbose=0
)
grid_search.fit(X_train, y_train)
print(f'Mejores params: {grid_search.best_params_}')
print(f'Mejor macro F1 (CV): {grid_search.best_score_:.4f}')

best_rf = grid_search.best_estimator_
y_pred_rf2 = best_rf.predict(X_test)
acc_rf2 = best_rf.score(X_test, y_test)
f1_rf2 = f1_score(y_test, y_pred_rf2, average='macro')
ba_rf2 = balanced_accuracy_score(y_test, y_pred_rf2)
print(f'Accuracy: {acc_rf2:.4f} ({acc_rf2*100:.1f}%), Macro F1: {f1_rf2:.4f}, Balanced Acc: {ba_rf2:.4f}')
print(classification_report(y_test, y_pred_rf2, target_names=['Bajo', 'Medio bajo', 'Medio alto', 'Alto']))

# ===== GRADIENT BOOSTING =====
print('--- GRADIENT BOOSTING ---')
param_grid_gb = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 5, 7],
    'learning_rate': [0.05, 0.1, 0.2],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}
grid_search_gb = GridSearchCV(
    GradientBoostingClassifier(random_state=42), param_grid_gb, cv=cv,
    scoring='f1_macro', n_jobs=-1, verbose=0
)
grid_search_gb.fit(X_train, y_train)
print(f'Mejores params: {grid_search_gb.best_params_}')
print(f'Mejor macro F1 (CV): {grid_search_gb.best_score_:.4f}')

best_gb = grid_search_gb.best_estimator_
y_pred_gb = best_gb.predict(X_test)
acc_gb = best_gb.score(X_test, y_test)
f1_gb = f1_score(y_test, y_pred_gb, average='macro')
ba_gb = balanced_accuracy_score(y_test, y_pred_gb)
print(f'Accuracy: {acc_gb:.4f} ({acc_gb*100:.1f}%), Macro F1: {f1_gb:.4f}, Balanced Acc: {ba_gb:.4f}')
print(classification_report(y_test, y_pred_gb, target_names=['Bajo', 'Medio bajo', 'Medio alto', 'Alto']))

# ===== COMPARATIVA =====
print('=' * 60)
print('TABLA COMPARATIVA')
print('=' * 60)
comp = pd.DataFrame({
    'Baseline':  (acc_dummy, f1_dummy, ba_dummy),
    'RF base':   (acc_rf1, f1_rf1, ba_rf1),
    'RF optim.': (acc_rf2, f1_rf2, ba_rf2),
    'GB optim.': (acc_gb, f1_gb, ba_gb),
}, index=['Accuracy', 'Macro F1', 'Balanced Acc']).T
print(comp.round(4))

# Mejor modelo
if f1_gb >= f1_rf2:
    mejor_modelo = best_gb
    y_pred_mejor = y_pred_gb
    nombre_mejor = 'Gradient Boosting'
else:
    mejor_modelo = best_rf
    y_pred_mejor = y_pred_rf2
    nombre_mejor = 'Random Forest'
print(f'\nMejor modelo: {nombre_mejor}')

# ===== GRAFICAS =====
clases = ['Bajo', 'Medio bajo', 'Medio alto', 'Alto']

# Confusion matrix
cm = confusion_matrix(y_test, y_pred_mejor)
fig, ax = plt.subplots(figsize=(8, 6))
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=clases)
disp.plot(ax=ax, cmap='Blues', values_format='d')
ax.set_title(f'Matriz de Confusión — {nombre_mejor} Optimizado')
ax.set_xlabel('Predicción del Modelo')
ax.set_ylabel('Valor Real')
plt.tight_layout()
plt.savefig('results/figures/05-matriz-confusion.png', dpi=150, bbox_inches='tight')
print('Guardada: results/figures/05-matriz-confusion.png')

# ROC
y_prob_mejor = mejor_modelo.predict_proba(X_test)
y_test_bin = label_binarize(y_test, classes=[1, 2, 3, 4])
colores = ['#2196F3', '#4CAF50', '#FF9800', '#F44336']
fig, ax = plt.subplots(figsize=(8, 6))
for i, (color, nombre) in enumerate(zip(colores, clases)):
    fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_prob_mejor[:, i])
    roc_auc = auc(fpr, tpr)
    ax.plot(fpr, tpr, color=color, lw=2, label=f'{nombre} (AUC = {roc_auc:.2f})')
ax.plot([0, 1], [0, 1], 'k--', lw=1, label='Aleatorio (AUC = 0.50)')
ax.set_xlim([0, 1])
ax.set_ylim([0, 1.05])
ax.set_xlabel('Tasa de Falsos Positivos (FPR)')
ax.set_ylabel('Tasa de Verdaderos Positivos (TPR)')
ax.set_title(f'Curvas ROC Multiclase — {nombre_mejor} Optimizado')
ax.legend(loc='lower right')
plt.tight_layout()
plt.savefig('results/figures/06-curva-roc.png', dpi=150, bbox_inches='tight')
print('Guardada: results/figures/06-curva-roc.png')

# Feature importance
importancias = mejor_modelo.feature_importances_
idx_imp = np.argsort(importancias)[::-1]
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(range(len(atributos)), importancias[idx_imp], color='steelblue')
ax.set_yticks(range(len(atributos)))
ax.set_yticklabels([atributos[i] for i in idx_imp])
ax.set_xlabel('Importancia (Gini)')
ax.set_title(f'Importancia de Variables — {nombre_mejor}')
ax.invert_yaxis()
plt.tight_layout()
plt.savefig('results/figures/07-feature-importance.png', dpi=150, bbox_inches='tight')
print('Guardada: results/figures/07-feature-importance.png')

# Error analysis
cm_norm = confusion_matrix(y_test, y_pred_mejor, normalize='true')
print('\nMatriz de confusion normalizada:')
cm_df = pd.DataFrame(cm_norm.round(3), index=clases, columns=clases)
print(cm_df)

print('\nErrores mas significativos (>10%):')
for i, clase_real in enumerate(clases):
    for j, clase_pred in enumerate(clases):
        if i != j and cm_norm[i][j] > 0.10:
            print(f'  {clase_real} -> confundido como {clase_pred}: {cm_norm[i][j]*100:.1f}%')

# Hipotesis
mejor_acc = max(acc_rf2, acc_gb)
mejor_f1 = max(f1_rf2, f1_gb)
print(f'\n{"=" * 60}')
print('EVALUACION DE HIPOTESIS')
print(f'{"=" * 60}')
print(f'Accuracy objetivo: >65%')
print(f'Accuracy obtenida: {mejor_acc*100:.1f}%')
if mejor_acc >= 0.65:
    print('HIPOTESIS CONFIRMADA')
    print(f'Supera el umbral propuesto en +{(mejor_acc - 0.65)*100:.1f} pp')
else:
    print(f'Hipotesis NO confirmada (faltan {(0.65 - mejor_acc)*100:.1f} pp)')
    print(f'Supera baseline trivial en +{(mejor_acc - acc_dummy)*100:.1f} pp')

# Feature importance text
print('\nImportancia de variables:')
for i in idx_imp:
    print(f'  {atributos[i]}: {importancias[i]:.4f}')

# Exportar metricas
metricas = {
    'mejor_modelo': nombre_mejor,
    'accuracy': round(mejor_acc, 4),
    'macro_f1': round(mejor_f1, 4),
    'balanced_accuracy': round(max(ba_rf2, ba_gb), 4),
    'baseline_accuracy': round(acc_dummy, 4),
    'mejora_sobre_baseline_pp': round((mejor_acc - acc_dummy) * 100, 1),
    'rf_optimizado': {
        'accuracy': round(acc_rf2, 4),
        'macro_f1': round(f1_rf2, 4),
        'params': {k: str(v) for k, v in grid_search.best_params_.items()}
    },
    'gb_optimizado': {
        'accuracy': round(acc_gb, 4),
        'macro_f1': round(f1_gb, 4),
        'params': {k: str(v) for k, v in grid_search_gb.best_params_.items()}
    }
}
with open('results/metrics/supervisado_metricas.json', 'w') as f:
    json.dump(metricas, f, indent=2)
print('\nMetricas exportadas a results/metrics/supervisado_metricas.json')
