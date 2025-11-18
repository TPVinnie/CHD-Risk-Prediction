"""
Architecture Diagram Generator for NHIS 2024 CHD Prediction System
Creates a comprehensive system architecture visualization
"""
import os
os.makedirs('outputs', exist_ok=True)


import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Create figure
fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis('off')

# Color scheme
color_data = '#E3F2FD'
color_processing = '#FFF3E0'
color_ml = '#F3E5F5'
color_deployment = '#E8F5E9'
color_monitoring = '#FFF9C4'

# Title
ax.text(5, 11.5, 'NHIS 2024 CHD Prediction System Architecture', 
        ha='center', va='top', fontsize=20, fontweight='bold')

# ============================================================================
# LAYER 1: DATA INGESTION
# ============================================================================
layer1_y = 10

# CDC Data Source
box1 = FancyBboxPatch((0.2, layer1_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_data, linewidth=2)
ax.add_patch(box1)
ax.text(1.1, layer1_y + 0.4, 'CDC NHIS 2024\nClarify github repo', 
        ha='center', va='center', fontsize=10, fontweight='bold')

# CSV File
box2 = FancyBboxPatch((2.5, layer1_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_data, linewidth=2)
ax.add_patch(box2)
ax.text(3.4, layer1_y + 0.4, 'adult_24.csv\n32K rows × 630 cols', 
        ha='center', va='center', fontsize=10, fontweight='bold')

# ETL Process
box3 = FancyBboxPatch((4.8, layer1_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_processing, linewidth=2)
ax.add_patch(box3)
ax.text(5.7, layer1_y + 0.5, 'ETL Pipeline', 
        ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(5.7, layer1_y + 0.15, 'Python + SQLAlchemy', 
        ha='center', va='center', fontsize=8)

# Arrows
arrow1 = FancyArrowPatch((2.0, layer1_y + 0.4), (2.5, layer1_y + 0.4),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow1)

arrow2 = FancyArrowPatch((4.3, layer1_y + 0.4), (4.8, layer1_y + 0.4),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow2)

# ============================================================================
# LAYER 2: DATABASE LAYER
# ============================================================================
layer2_y = 8.5

# PostgreSQL Database
box4 = FancyBboxPatch((1.5, layer2_y), 4, 1, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_data, linewidth=2)
ax.add_patch(box4)
ax.text(3.5, layer2_y + 0.7, 'PostgreSQL Database', 
        ha='center', va='center', fontsize=12, fontweight='bold')
ax.text(3.5, layer2_y + 0.4, 'nhis_adult_2024 table', 
        ha='center', va='center', fontsize=9)
ax.text(3.5, layer2_y + 0.15, 'Indexed columns | Optimized dtypes', 
        ha='center', va='center', fontsize=8, style='italic')

# Arrow from ETL to Database
arrow3 = FancyArrowPatch((5.7, layer1_y), (3.5, layer2_y + 1),
                         arrowstyle='->', mutation_scale=20, linewidth=2, 
                         color='black', connectionstyle="arc3,rad=.3")
ax.add_patch(arrow3)

# Data Quality Box
box5 = FancyBboxPatch((6, layer2_y), 1.8, 1, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_monitoring, linewidth=2)
ax.add_patch(box5)
ax.text(6.9, layer2_y + 0.7, 'Data Quality', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(6.9, layer2_y + 0.45, '• Validation', 
        ha='center', va='center', fontsize=8)
ax.text(6.9, layer2_y + 0.25, '• Completeness', 
        ha='center', va='center', fontsize=8)
ax.text(6.9, layer2_y + 0.05, '• Consistency', 
        ha='center', va='center', fontsize=8)

# ============================================================================
# LAYER 3: ANALYTICS LAYER
# ============================================================================
layer3_y = 6.8

# SQL Analytics
box6 = FancyBboxPatch((0.5, layer3_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_processing, linewidth=2)
ax.add_patch(box6)
ax.text(1.4, layer3_y + 0.5, 'SQL Queries', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(1.4, layer3_y + 0.2, 'Descriptive Stats', 
        ha='center', va='center', fontsize=8)

# Python EDA
box7 = FancyBboxPatch((2.8, layer3_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_processing, linewidth=2)
ax.add_patch(box7)
ax.text(3.7, layer3_y + 0.5, 'Python EDA', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(3.7, layer3_y + 0.2, 'Pandas + Seaborn', 
        ha='center', va='center', fontsize=8)

# Feature Engineering
box8 = FancyBboxPatch((5.1, layer3_y), 1.8, 0.8, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_processing, linewidth=2)
ax.add_patch(box8)
ax.text(6.0, layer3_y + 0.5, 'Feature Eng.', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(6.0, layer3_y + 0.2, 'Transform + Create', 
        ha='center', va='center', fontsize=8)

# Arrows from Database
arrow4 = FancyArrowPatch((2.5, layer2_y), (1.4, layer3_y + 0.8),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow4)

arrow5 = FancyArrowPatch((3.5, layer2_y), (3.7, layer3_y + 0.8),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow5)

arrow6 = FancyArrowPatch((4.5, layer2_y), (6.0, layer3_y + 0.8),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow6)

# ============================================================================
# LAYER 4: MACHINE LEARNING LAYER
# ============================================================================
layer4_y = 4.8

# ML Pipeline
box9 = FancyBboxPatch((1.2, layer4_y), 5.6, 1.2, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_ml, linewidth=2)
ax.add_patch(box9)
ax.text(4.0, layer4_y + 0.95, 'Machine Learning Pipeline', 
        ha='center', va='center', fontsize=12, fontweight='bold')

# Sub-components of ML Pipeline
ax.text(1.8, layer4_y + 0.6, 'Preprocessing', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(1.8, layer4_y + 0.4, '• Imputation', ha='center', va='center', fontsize=7)
ax.text(1.8, layer4_y + 0.25, '• Scaling', ha='center', va='center', fontsize=7)
ax.text(1.8, layer4_y + 0.1, '• SMOTE', ha='center', va='center', fontsize=7)

ax.text(3.2, layer4_y + 0.6, 'Feature Selection', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(3.2, layer4_y + 0.4, '• Mutual Info', ha='center', va='center', fontsize=7)
ax.text(3.2, layer4_y + 0.25, '• RF Importance', ha='center', va='center', fontsize=7)
ax.text(3.2, layer4_y + 0.1, 'Top 20 Features', ha='center', va='center', fontsize=7)

ax.text(4.6, layer4_y + 0.6, 'Model Training', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(4.6, layer4_y + 0.4, '• Logistic Reg.', ha='center', va='center', fontsize=7)
ax.text(4.6, layer4_y + 0.25, '• Random Forest', ha='center', va='center', fontsize=7)
ax.text(4.6, layer4_y + 0.1, '• XGBoost/LGBM', ha='center', va='center', fontsize=7)

ax.text(6.0, layer4_y + 0.6, 'Evaluation', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(6.0, layer4_y + 0.4, '• ROC AUC', ha='center', va='center', fontsize=7)
ax.text(6.0, layer4_y + 0.25, '• F1 Score', ha='center', va='center', fontsize=7)
ax.text(6.0, layer4_y + 0.1, '• Cross-Val', ha='center', va='center', fontsize=7)

# Arrow from analytics to ML
arrow7 = FancyArrowPatch((4.0, layer3_y), (4.0, layer4_y + 1.2),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow7)

# ============================================================================
# LAYER 5: MODEL ARTIFACTS
# ============================================================================
layer5_y = 3.2

# Best Model
box10 = FancyBboxPatch((1.5, layer5_y), 1.8, 0.7, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_ml, linewidth=2)
ax.add_patch(box10)
ax.text(2.4, layer5_y + 0.45, 'Best Model', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(2.4, layer5_y + 0.15, 'XGBoost/LGBM', 
        ha='center', va='center', fontsize=8)

# Preprocessing Artifacts
box11 = FancyBboxPatch((3.8, layer5_y), 1.8, 0.7, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_ml, linewidth=2)
ax.add_patch(box11)
ax.text(4.7, layer5_y + 0.45, 'Artifacts', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(4.7, layer5_y + 0.15, 'Scaler + Imputer', 
        ha='center', va='center', fontsize=8)

# Feature List
box12 = FancyBboxPatch((6.1, layer5_y), 1.8, 0.7, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_ml, linewidth=2)
ax.add_patch(box12)
ax.text(7.0, layer5_y + 0.45, 'Feature Config', 
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(7.0, layer5_y + 0.15, 'Selected Features', 
        ha='center', va='center', fontsize=8)

# Arrows from ML Pipeline
arrow8 = FancyArrowPatch((2.8, layer4_y), (2.4, layer5_y + 0.7),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow8)

arrow9 = FancyArrowPatch((4.0, layer4_y), (4.7, layer5_y + 0.7),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow9)

arrow10 = FancyArrowPatch((5.2, layer4_y), (7.0, layer5_y + 0.7),
                         arrowstyle='->', mutation_scale=20, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow10)

# ============================================================================
# LAYER 6: DEPLOYMENT LAYER
# ============================================================================
layer6_y = 1.5

# REST API
box13 = FancyBboxPatch((0.8, layer6_y), 2, 0.9, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_deployment, linewidth=2)
ax.add_patch(box13)
ax.text(1.8, layer6_y + 0.6, 'REST API', 
        ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(1.8, layer6_y + 0.35, 'FastAPI/Flask', 
        ha='center', va='center', fontsize=9)
ax.text(1.8, layer6_y + 0.1, '/predict endpoint', 
        ha='center', va='center', fontsize=8, style='italic')

# LLM Agent
box14 = FancyBboxPatch((3.3, layer6_y), 2, 0.9, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_deployment, linewidth=2)
ax.add_patch(box14)
ax.text(4.3, layer6_y + 0.6, 'LLM Agent', 
        ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(4.3, layer6_y + 0.35, 'LangChain/OpenAI', 
        ha='center', va='center', fontsize=9)
ax.text(4.3, layer6_y + 0.1, 'Explain predictions', 
        ha='center', va='center', fontsize=8, style='italic')

# Dashboard
box15 = FancyBboxPatch((5.8, layer6_y), 2, 0.9, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_deployment, linewidth=2)
ax.add_patch(box15)
ax.text(6.8, layer6_y + 0.6, 'Dashboard', 
        ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(6.8, layer6_y + 0.35, 'Streamlit/Plotly', 
        ha='center', va='center', fontsize=9)
ax.text(6.8, layer6_y + 0.1, 'Interactive UI', 
        ha='center', va='center', fontsize=8, style='italic')

# Arrows from artifacts to deployment
arrow11 = FancyArrowPatch((2.4, layer5_y), (1.8, layer6_y + 0.9),
                         arrowstyle='->', mutation_scale=20, linewidth=2, 
                         color='black', connectionstyle="arc3,rad=-.3")
ax.add_patch(arrow11)

arrow12 = FancyArrowPatch((4.7, layer5_y), (4.3, layer6_y + 0.9),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow12)

arrow13 = FancyArrowPatch((7.0, layer5_y), (6.8, layer6_y + 0.9),
                         arrowstyle='->', mutation_scale=20, linewidth=2, 
                         color='black', connectionstyle="arc3,rad=.3")
ax.add_patch(arrow13)

# ============================================================================
# LAYER 7: END USERS
# ============================================================================
layer7_y = 0.2

# Clinical Users
box16 = FancyBboxPatch((1.5, layer7_y), 1.5, 0.5, 
                       boxstyle="round,pad=0.05", 
                       edgecolor='black', facecolor='#FFEBEE', linewidth=1.5)
ax.add_patch(box16)
ax.text(2.25, layer7_y + 0.25, 'Clinical Users', 
        ha='center', va='center', fontsize=9, fontweight='bold')

# Data Scientists
box17 = FancyBboxPatch((3.5, layer7_y), 1.5, 0.5, 
                       boxstyle="round,pad=0.05", 
                       edgecolor='black', facecolor='#FFEBEE', linewidth=1.5)
ax.add_patch(box17)
ax.text(4.25, layer7_y + 0.25, 'Data Scientists', 
        ha='center', va='center', fontsize=9, fontweight='bold')

# Researchers
box18 = FancyBboxPatch((5.5, layer7_y), 1.5, 0.5, 
                       boxstyle="round,pad=0.05", 
                       edgecolor='black', facecolor='#FFEBEE', linewidth=1.5)
ax.add_patch(box18)
ax.text(6.25, layer7_y + 0.25, 'Researchers', 
        ha='center', va='center', fontsize=9, fontweight='bold')

# Arrows to users
arrow14 = FancyArrowPatch((1.8, layer6_y), (2.25, layer7_y + 0.5),
                         arrowstyle='->', mutation_scale=15, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow14)

arrow15 = FancyArrowPatch((4.3, layer6_y), (4.25, layer7_y + 0.5),
                         arrowstyle='->', mutation_scale=15, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow15)

arrow16 = FancyArrowPatch((6.8, layer6_y), (6.25, layer7_y + 0.5),
                         arrowstyle='->', mutation_scale=15, linewidth=1.5, 
                         color='gray', linestyle='--')
ax.add_patch(arrow16)

# ============================================================================
# SIDE PANEL: MONITORING & FEEDBACK
# ============================================================================

# Monitoring box
box19 = FancyBboxPatch((8.2, 4), 1.6, 3.5, 
                       boxstyle="round,pad=0.1", 
                       edgecolor='black', facecolor=color_monitoring, linewidth=2)
ax.add_patch(box19)
ax.text(9.0, 7.2, 'Monitoring &', 
        ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(9.0, 6.9, 'Feedback Loop', 
        ha='center', va='center', fontsize=11, fontweight='bold')

ax.text(9.0, 6.4, 'Performance', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(9.0, 6.15, '• Accuracy tracking', ha='center', va='center', fontsize=7)
ax.text(9.0, 5.95, '• Drift detection', ha='center', va='center', fontsize=7)

ax.text(9.0, 5.5, 'Logging', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(9.0, 5.25, '• Predictions', ha='center', va='center', fontsize=7)
ax.text(9.0, 5.05, '• Errors', ha='center', va='center', fontsize=7)

ax.text(9.0, 4.6, 'Retraining', 
        ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(9.0, 4.35, '• New data', ha='center', va='center', fontsize=7)
ax.text(9.0, 4.15, '• Model updates', ha='center', va='center', fontsize=7)

# Feedback arrows
arrow17 = FancyArrowPatch((8.2, 5.5), (6.8, layer6_y + 0.5),
                         arrowstyle='<->', mutation_scale=15, linewidth=1.5, 
                         color='red', linestyle=':', connectionstyle="arc3,rad=.5")
ax.add_patch(arrow17)

arrow18 = FancyArrowPatch((8.2, 6.5), (5.5, layer2_y + 0.5),
                         arrowstyle='<-', mutation_scale=15, linewidth=1.5, 
                         color='red', linestyle=':', connectionstyle="arc3,rad=.3")
ax.add_patch(arrow18)

# ============================================================================
# LEGEND
# ============================================================================

legend_elements = [
    mpatches.Patch(facecolor=color_data, edgecolor='black', label='Data Layer'),
    mpatches.Patch(facecolor=color_processing, edgecolor='black', label='Processing Layer'),
    mpatches.Patch(facecolor=color_ml, edgecolor='black', label='ML Layer'),
    mpatches.Patch(facecolor=color_deployment, edgecolor='black', label='Deployment Layer'),
    mpatches.Patch(facecolor=color_monitoring, edgecolor='black', label='Monitoring Layer')
]

ax.legend(handles=legend_elements, loc='upper right', fontsize=9, 
          frameon=True, fancybox=True, shadow=True)

# Add technical stack information
ax.text(0.2, 0.05, 'Tech Stack: Python | PostgreSQL | scikit-learn | XGBoost | LightGBM | FastAPI | LangChain | Streamlit', 
        ha='left', va='bottom', fontsize=8, style='italic', color='gray')

plt.tight_layout()
plt.savefig('outputs/architecture_diagram.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig('outputs/architecture_diagram.pdf', bbox_inches='tight', facecolor='white')

print("✓ Architecture diagram saved:")
print("  - outputs/architecture_diagram.png")
print("  - outputs/architecture_diagram.pdf")