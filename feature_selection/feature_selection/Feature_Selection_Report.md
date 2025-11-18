# Feature Selection Analysis for CHDEV_A Prediction

## Executive Summary

From an initial dataset with **630 columns**, I've identified the **15 most important predictors** of CHDEV_A (coronary heart disease) using a comprehensive, multi-method feature selection approach. The analysis combined four different techniques to ensure robust and reliable feature identification.

**Key Finding:** The strongest predictor is **MIEV_A** (myocardial infarction/heart attack), ranking #1 across ALL four methods, followed by **AGEP_A** (age) as the second most important predictor.

---

## Top 15 Features (Ranked by Combined Score)

1. **MIEV_A** - Myocardial infarction (heart attack) indicator
2. **AGEP_A** - Age of person
3. **PHSTAT_A** - Physical health status
4. **HYPEV_A** - Hypertension indicator
5. **CHLEV_A** - High cholesterol indicator
6. **ANGEV_A** - Angina indicator
7. **KIDWEAKEV_A** - Kidney weakness/disease indicator
8. **SPOUSAGETC_A** - Spouse age
9. **HIKIND02_A** - Health insurance kind/type
10. **CTSCANEV1_A** - CT scan history
11. **STREV_A** - Stroke indicator
12. **DIFF_A** - Difficulty indicator (physical limitations)
13. **DIBEV_A** - Diabetes indicator
14. **COPDEV_A** - COPD (lung disease) indicator
15. **POVRATTC_A** - Poverty ratio

---

## Methodology: How We Selected These Features

### Overview
Rather than relying on a single method, I used **four complementary approaches** and combined their results to identify the most robust predictors. This ensemble approach reduces bias and captures different aspects of feature importance.

### Step-by-Step Process

#### 1. Data Preparation
- **Starting point:** 16,314 observations × 630 features
- **Target variable:** CHDEV_A (coronary heart disease)
  - Recoded as binary: 1 = has CHD (1,055 cases, 6.49%), 0 = no CHD (15,203 cases)
  - Removed codes 7 and 9 (likely "refused" or "don't know" responses)

#### 2. Data Cleaning
- **Removed constant features:** 10 features with no variability
- **Removed non-numeric features:** 2 text columns
- **Handled missing data:** 
  - Removed 243 features with >80% missing values
  - Imputed remaining missing values with median
- **Final dataset:** 16,258 observations × 374 features

#### 3. Four Feature Selection Methods

##### Method 1: Correlation Analysis
**What it measures:** Linear relationship between each feature and the target

**How it works:** Calculates Pearson correlation coefficient between each feature and CHDEV_A

**Strengths:**
- Simple and interpretable
- Captures linear relationships
- Fast to compute

**Top features:** MIEV_A (0.45), AGEP_A (0.25), MEDICARE_A (0.24)

---

##### Method 2: Mutual Information
**What it measures:** How much information one variable provides about another (captures non-linear relationships)

**How it works:** Measures the reduction in uncertainty about the target when we know the feature value

**Strengths:**
- Captures non-linear relationships
- Model-agnostic
- Can detect complex dependencies

**Top features:** MIEV_A (0.057), AGEP_A (0.037), MEDICARE_A (0.030)

---

##### Method 3: Random Forest Feature Importance
**What it measures:** How much each feature contributes to prediction accuracy in a tree ensemble

**How it works:** 
- Trains a Random Forest classifier (100 trees, max depth 10)
- Measures how much prediction accuracy decreases when each feature is randomly shuffled

**Strengths:**
- Captures non-linear relationships and interactions
- Handles multicollinearity well
- Based on actual predictive performance

**Top features:** MIEV_A (0.138), ANGEV_A (0.063), AGEP_A (0.025)

---

##### Method 4: Gradient Boosting Feature Importance
**What it measures:** How often and how effectively each feature is used in the boosting model

**How it works:**
- Trains a Gradient Boosting classifier (100 estimators, max depth 5)
- Sums the gain (improvement in accuracy) from splits on each feature

**Strengths:**
- Powerful predictive model
- Good at handling complex interactions
- Different perspective from Random Forest

**Top features:** MIEV_A (0.388), AGEP_A (0.067), ANGEV_A (0.062)

---

#### 4. Combining Rankings

For each method, I ranked all features (1 = most important). Then I:
1. Calculated the **average rank** across all four methods
2. Selected the **15 features with the lowest average rank**

This ensemble approach ensures that the selected features are:
- Consistently important across different perspectives
- Robust to method-specific biases
- Likely to perform well in various modeling approaches

---

## Key Insights

### Medical Relevance
The top features make strong clinical sense:
- **Cardiovascular history** (MIEV_A, ANGEV_A, STREV_A) - Previous heart issues strongly predict CHD
- **Risk factors** (HYPEV_A, CHLEV_A, DIBEV_A) - Classic cardiovascular risk factors
- **Demographics** (AGEP_A, SPOUSAGETC_A) - Age is a well-known CHD risk factor
- **Comorbidities** (COPDEV_A, KIDWEAKEV_A) - Related health conditions
- **Socioeconomic** (POVRATTC_A) - Known social determinant of health

### Statistical Strength
- **MIEV_A** was ranked #1 by ALL four methods - extremely strong signal
- **AGEP_A** consistently ranked in top 3 across methods
- Most selected features appear in top 20 of at least three methods

### Class Imbalance Note
The dataset is imbalanced (6.49% have CHD). When building your model:
- Consider using class weights
- Use appropriate evaluation metrics (precision, recall, F1, AUC-ROC)
- Consider resampling techniques if needed

---

## Next Steps for Model Building

### 1. Model Selection
With these 15 features, you can now build predictive models. Consider:
- **Logistic Regression** - Good baseline, interpretable
- **Random Forest** - Handles non-linearity and interactions
- **Gradient Boosting** (XGBoost, LightGBM) - Often best performance
- **Neural Networks** - For complex patterns

### 2. Model Evaluation
Use appropriate metrics for imbalanced data:
- **AUC-ROC / AUC-PR** - Overall discrimination ability
- **F1 Score** - Balance of precision and recall
- **Sensitivity/Specificity** - Clinical utility
- **Calibration plots** - Probability accuracy

### 3. Validation Strategy
- Use **cross-validation** (5 or 10-fold)
- Consider **stratified sampling** to maintain class balance
- Hold out a **test set** for final evaluation

### 4. Feature Engineering (Optional)
Consider creating:
- **Interaction terms** (e.g., Age × Hypertension)
- **Polynomial features** for age
- **Risk scores** combining multiple cardiovascular risk factors

### 5. Model Interpretation
Use techniques like:
- **Feature importance plots**
- **SHAP values** - Explain individual predictions
- **Partial dependence plots** - Show feature effects

---

## Files Generated

1. **`top_15_features.csv`** - Detailed metrics for the top 15 features
2. **`feature_rankings.csv`** - Complete rankings for all 374 features
3. **`top_15_features_visualization.png`** - Visual comparison of all four methods
4. **`top_15_features_ranking.png`** - Combined ranking visualization

---

## Why This Approach Works

### Advantages of Multi-Method Selection:
1. **Robustness** - Features important across multiple methods are more reliable
2. **Balanced** - Captures both linear and non-linear relationships
3. **Reduces overfitting** - Less likely to select spurious features
4. **Interpretable** - Can explain why each feature was selected

### Validation of Results:
The strong clinical coherence of selected features (heart attack history, age, cardiovascular risk factors) provides external validation that our statistical methods are capturing real, meaningful predictors rather than noise.

---

## Technical Details

### Software & Libraries Used
- **Python 3** with pandas, numpy, scikit-learn, matplotlib, seaborn
- **Random Forest:** 100 trees, max_depth=10, random_state=42
- **Gradient Boosting:** 100 estimators, max_depth=5, random_state=42
- **Mutual Information:** n_neighbors=3, random_state=42

### Reproducibility
All analysis was conducted with fixed random seeds (42) for reproducibility. You can rerun the analysis with different parameters if needed.

---

## Questions?

If you need help with:
- Building models with these features
- Interpreting specific features
- Handling the class imbalance
- Further feature engineering

Feel free to ask! I'm here to help you build the best possible predictive model for CHDEV_A.
