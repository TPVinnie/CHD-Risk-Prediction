# Import libs
import os
os.makedirs('models', exist_ok=True)
os.makedirs('outputs/visualizations', exist_ok=True)
os.makedirs('logs', exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve, precision_recall_curve, f1_score, accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.feature_selection import mutual_info_classif
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from imblearn.over_sampling import SMOTE
import joblib

from datetime import datetime
# Create timestamp for this run
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')


# Create unique run ID
run_id = datetime.now().strftime('%Y%m%d_%H%M%S')
print(f"Run ID: {run_id}")
os.makedirs(f'outputs/run_{run_id}/visualizations', exist_ok=True)
os.makedirs(f'models/run_{run_id}', exist_ok=True)

plt.style.use('seaborn-v0_8-darkgrid')
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

# Database connection
DB_CONFIG = {
    'host': 'localhost',
    'port': '5432',
    'database': 'nhis_2024',
    'user': 'postgres',
    'password': '0000'  # Update if different
}

connection_string = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
engine = create_engine(connection_string)
print("✓ Database connection established")

# Load data
print("\nLoading data...")
df = pd.read_sql("SELECT * FROM nhis_adult_2024", engine)
df.columns = df.columns.str.lower()  # Convert to lowercase
print(f"✓ Loaded {df.shape[0]} records with {df.shape[1]} features")

# Create target variable
df['target_chd'] = (df['chdev_a'] == 1).astype(int)
print(f"\nTarget distribution:\n{df['target_chd'].value_counts()}")
print(f"CHD Prevalence: {df['target_chd'].mean():.2%}")

# Select features that likely exist
feature_cols = []
for col in ['agep_a', 'sex_a', 'region', 'dibev_a', 'hypev_a', 'astev_a', 
            'phstat_a', 'smkcigst_a', 'educp_a', 'notcov_a', 'hispallp_a', 'raceallp_a']:
    if col in df.columns:
        feature_cols.append(col)

print(f"\n✓ Using {len(feature_cols)} features")




# Prepare data
X = df[feature_cols].copy()
y = df['target_chd'].copy()

# Remove rows where target is missing
valid_idx = y.notna()
X = X[valid_idx]
y = y[valid_idx]

print(f"✓ Data prepared: {X.shape}")

# Handle missing values
imputer = SimpleImputer(strategy='median')
X_imputed = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_imputed, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
)
print(f"✓ Train: {X_train.shape}, Test: {X_test.shape}")

# Scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Handle imbalance with SMOTE
smote = SMOTE(random_state=RANDOM_STATE)
X_train_balanced, y_train_balanced = smote.fit_resample(X_train_scaled, y_train)
print(f"✓ Applied SMOTE: {X_train_balanced.shape}")

# Train models
print("\n" + "="*60)
print("TRAINING MODELS")
print("="*60)

models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=RANDOM_STATE, n_jobs=-1),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=RANDOM_STATE),
    'XGBoost': XGBClassifier(n_estimators=100, random_state=RANDOM_STATE, eval_metric='logloss'),
    'LightGBM': LGBMClassifier(n_estimators=100, random_state=RANDOM_STATE, verbose=-1)
}

results = {}
for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train_balanced, y_train_balanced)
    
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc = roc_auc_score(y_test, y_pred_proba)
    
    results[name] = {'accuracy': acc, 'f1_score': f1, 'roc_auc': roc, 'model': model}
    
    print(f"  Accuracy: {acc:.4f}")
    print(f"  F1 Score: {f1:.4f}")
    print(f"  ROC AUC: {roc:.4f}")

# Best model
best_model_name = max(results, key=lambda x: results[x]['roc_auc'])
best_model = results[best_model_name]['model']

print("\n" + "="*60)
print(f"BEST MODEL: {best_model_name}")
print(f"ROC AUC: {results[best_model_name]['roc_auc']:.4f}")
print("="*60)


# VISUALIZATIONS
print("\nCreating visualizations...")

# 1. Model Comparison Plot
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
model_names = list(results.keys())
roc_scores = [results[m]['roc_auc'] for m in model_names]
plt.barh(model_names, roc_scores, color='steelblue')
plt.xlabel('ROC AUC Score')
plt.title('Model Performance Comparison', fontsize=12, fontweight='bold')
plt.xlim(0, 1)

plt.subplot(1, 2, 2)
f1_scores = [results[m]['f1_score'] for m in model_names]
plt.barh(model_names, f1_scores, color='coral')
plt.xlabel('F1 Score')
plt.title('F1 Score Comparison', fontsize=12, fontweight='bold')
plt.xlim(0, 1)

plt.tight_layout()
plt.savefig(f'outputs/run_{run_id}/visualizations/model_comparison_{timestamp}.png', dpi=300, bbox_inches='tight')
print(f"✓ Saved: outputs/run_{run_id}/visualizations/model_comparison.png")

# 2. Confusion Matrix for Best Model
y_pred_best = best_model.predict(X_test_scaled)
cm = confusion_matrix(y_test, y_pred_best)

plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False)
plt.title(f'Confusion Matrix - {best_model_name}', fontsize=14, fontweight='bold')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.savefig(f'outputs/run_{run_id}/visualizations/confusion_matrix_{timestamp}.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/run_{run_id}/visualizations/confusion_matrix.png")

# 3. ROC Curve
y_pred_proba_best = best_model.predict_proba(X_test_scaled)[:, 1]
fpr, tpr, _ = roc_curve(y_test, y_pred_proba_best)

plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, linewidth=2, label=f'ROC (AUC = {results[best_model_name]["roc_auc"]:.3f})')
plt.plot([0, 1], [0, 1], 'k--', linewidth=1)
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title(f'ROC Curve - {best_model_name}', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(f'outputs/run_{run_id}/visualizations/roc_curve_{timestamp}.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/run_{run_id}/visualizations/roc_curve.png")

plt.close('all')

print("="*60)


# Save model
joblib.dump(best_model, f'models/run_{run_id}/best_model_{best_model_name.lower().replace(" ", "_")}_{timestamp}.pkl')
joblib.dump(scaler, f'models/run_{run_id}/scaler_{timestamp}.pkl')
joblib.dump(imputer, f'models/run_{run_id}/imputer_{timestamp}.pkl')

# Save metadata
metadata = {
    'model_name': best_model_name,
    'training_date': datetime.now().isoformat(),
    'metrics': {k: v for k, v in results[best_model_name].items() if k != 'model'},
    'features': feature_cols
}

import json
with open(f'models/model_metadata_{timestamp}.json', 'w') as f:
    json.dump(metadata, f, indent=4)

print("\n✓ Model saved successfully!")
print("✓ Pipeline complete!")