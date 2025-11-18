# Import libs
import os
os.makedirs('outputs/visualizations', exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import warnings
warnings.filterwarnings('ignore')




plt.style.use('seaborn-v0_8-darkgrid')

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



#  EXPLORATORY DATA ANALYSIS (EDA)

print("\n" + "="*60)
print("EXPLORATORY DATA ANALYSIS")
print("="*60)


# ============================================================================
# 1. TARGET VARIABLE DISTRIBUTION
# ============================================================================
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
df['target_chd'].value_counts().plot(kind='bar', color=['skyblue', 'salmon'])
plt.title('CHD Distribution', fontsize=12, fontweight='bold')
plt.xlabel('CHD Status (0=No, 1=Yes)')
plt.ylabel('Count')
plt.xticks(rotation=0)
for i, v in enumerate(df['target_chd'].value_counts()):
    plt.text(i, v + 100, str(v), ha='center', fontweight='bold')

plt.subplot(1, 3, 2)
labels = ['No CHD', 'CHD']
sizes = df['target_chd'].value_counts()
colors = ['skyblue', 'salmon']
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
plt.title('CHD Prevalence', fontsize=12, fontweight='bold')

plt.subplot(1, 3, 3)
if 'agep_a' in df.columns:
    df[df['target_chd']==0]['agep_a'].hist(alpha=0.6, bins=30, label='No CHD', color='skyblue')
    df[df['target_chd']==1]['agep_a'].hist(alpha=0.6, bins=30, label='CHD', color='salmon')
    plt.title('Age Distribution by CHD', fontsize=12, fontweight='bold')
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    plt.legend()

plt.tight_layout()
plt.savefig('outputs/visualizations/01_target_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 01_target_analysis.png")

# ============================================================================
# 2. DEMOGRAPHIC DISTRIBUTIONS
# ============================================================================
plt.figure(figsize=(15, 5))

# Sex distribution
plt.subplot(1, 3, 1)
if 'sex_a' in df.columns:
    sex_chd = pd.crosstab(df['sex_a'], df['target_chd'], normalize='index') * 100
    sex_chd.plot(kind='bar', color=['skyblue', 'salmon'], ax=plt.gca())
    plt.title('CHD Prevalence by Sex', fontsize=12, fontweight='bold')
    plt.xlabel('Sex (1=Male, 2=Female)')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(['No CHD', 'CHD'])

# Regional distribution
plt.subplot(1, 3, 2)
if 'region' in df.columns:
    region_chd = pd.crosstab(df['region'], df['target_chd'], normalize='index') * 100
    region_chd.plot(kind='bar', color=['skyblue', 'salmon'], ax=plt.gca())
    plt.title('CHD Prevalence by Region', fontsize=12, fontweight='bold')
    plt.xlabel('Region')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(['No CHD', 'CHD'])

# Age groups
plt.subplot(1, 3, 3)
if 'agep_a' in df.columns:
    df['age_group'] = pd.cut(df['agep_a'], bins=[0, 30, 40, 50, 60, 70, 120], 
                              labels=['<30', '30-39', '40-49', '50-59', '60-69', '70+'])
    age_chd = pd.crosstab(df['age_group'], df['target_chd'], normalize='index') * 100
    age_chd[1].plot(kind='bar', color='coral', ax=plt.gca())
    plt.title('CHD Prevalence by Age Group', fontsize=12, fontweight='bold')
    plt.xlabel('Age Group')
    plt.ylabel('CHD Prevalence (%)')
    plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('outputs/visualizations/02_demographic_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 02_demographic_analysis.png")

# ============================================================================
# 3. HEALTH STATUS & RISK FACTORS
# ============================================================================
plt.figure(figsize=(15, 5))

# General health status
plt.subplot(1, 3, 1)
if 'phstat_a' in df.columns:
    health_labels = {1: 'Excellent', 2: 'Very Good', 3: 'Good', 4: 'Fair', 5: 'Poor'}
    df['health_label'] = df['phstat_a'].map(health_labels)
    health_chd = df.groupby('health_label')['target_chd'].mean() * 100
    health_chd = health_chd.reindex(['Excellent', 'Very Good', 'Good', 'Fair', 'Poor'])
    health_chd.plot(kind='barh', color='steelblue', ax=plt.gca())
    plt.title('CHD Prevalence by Health Status', fontsize=12, fontweight='bold')
    plt.xlabel('CHD Prevalence (%)')
    plt.ylabel('Health Status')

# Chronic conditions
plt.subplot(1, 3, 2)
conditions_data = []
if 'dibev_a' in df.columns:
    conditions_data.append(('Diabetes', df[df['dibev_a']==1]['target_chd'].mean() * 100))
if 'hypev_a' in df.columns:
    conditions_data.append(('Hypertension', df[df['hypev_a']==1]['target_chd'].mean() * 100))
if 'astev_a' in df.columns:
    conditions_data.append(('Asthma', df[df['astev_a']==1]['target_chd'].mean() * 100))

if conditions_data:
    conditions_df = pd.DataFrame(conditions_data, columns=['Condition', 'CHD_Prevalence'])
    plt.barh(conditions_df['Condition'], conditions_df['CHD_Prevalence'], color='coral')
    plt.title('CHD Prevalence with Chronic Conditions', fontsize=12, fontweight='bold')
    plt.xlabel('CHD Prevalence (%)')

# Smoking status
plt.subplot(1, 3, 3)
if 'smkcigst_a' in df.columns:
    smoke_labels = {1: 'Current-Daily', 2: 'Current-SomeDays', 3: 'Former', 4: 'Never'}
    df['smoke_label'] = df['smkcigst_a'].map(smoke_labels)
    smoke_chd = df.groupby('smoke_label')['target_chd'].mean() * 100
    smoke_chd.plot(kind='bar', color='teal', ax=plt.gca())
    plt.title('CHD Prevalence by Smoking Status', fontsize=12, fontweight='bold')
    plt.ylabel('CHD Prevalence (%)')
    plt.xlabel('Smoking Status')
    plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('outputs/visualizations/03_health_risk_factors.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 03_health_risk_factors.png")

# ============================================================================
# 4. CORRELATION HEATMAP
# ============================================================================
plt.figure(figsize=(10, 8))

# Select numeric columns for correlation
numeric_features = []
for col in ['agep_a', 'sex_a', 'dibev_a', 'hypev_a', 'astev_a', 'phstat_a', 'target_chd']:
    if col in df.columns:
        numeric_features.append(col)

if len(numeric_features) > 2:
    corr_data = df[numeric_features].corr()
    sns.heatmap(corr_data, annot=True, fmt='.2f', cmap='coolwarm', center=0, 
                square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('Feature Correlation Matrix', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/visualizations/04_correlation_matrix.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 04_correlation_matrix.png")



# ============================================================================
# 5. MISSING DATA ANALYSIS
# ============================================================================
missing_data = df[feature_cols].isnull().sum()
missing_pct = (missing_data / len(df)) * 100

plt.figure(figsize=(12, 6))

# If selected features have missing data, show them
if missing_pct.max() > 0:
    missing_pct[missing_pct > 0].sort_values(ascending=False).plot(kind='barh', color='indianred')
    plt.xlabel('Missing Data (%)')
    plt.title('Missing Data by Feature', fontsize=14, fontweight='bold')
else:
    # Otherwise show overall dataset missingness
    all_missing_pct = (df.isnull().sum() / len(df) * 100).sort_values(ascending=False).head(20)
    all_missing_pct.plot(kind='barh', color='indianred')
    plt.xlabel('Missing Data (%)')
    plt.title('Top 20 Variables with Missing Data (Selected features are complete)', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/visualizations/05_missing_data.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 05_missing_data.png")
plt.close()