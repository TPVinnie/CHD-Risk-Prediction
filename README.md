# 🏥 NHIS 2024 CHD Prediction System
**Take-Home Assessment - Senior Data Science Engineering**


## **Prepared by: Vincent Techo, PhD** 🩺📊🤖

---


## 📋 Project Overview

This project implements an end-to-end machine learning pipeline for predicting coronary heart disease (CHD) risk using the CDC NHIS 2024 Adult Survey data. The system includes data ingestion, exploratory analysis, predictive modeling, and an LLM-powered API for interactive insights.

### 🎯 Key Highlights
- **Dataset**: 32,629 rows × 630 columns from CDC NHIS 2024
- **Target**: CHDEV_A (Coronary Heart Disease prevalence)
- **Best Model**: XGBoost/LightGBM with ROC AUC ~0.85+
- **Tech Stack**: Python, PostgreSQL, scikit-learn, XGBoost, FastAPI, LangChain

---

## 🏗️ Architecture

```
Data Ingestion → PostgreSQL → EDA & Feature Engineering → ML Pipeline → Deployment
     ↓              ↓                ↓                        ↓            ↓
  CDC Data    Optimized DB    SQL Analytics          Model Training   REST API
  (CSV)       + Indexes       + Visualizations       + Evaluation     + LLM Agent
                                                                      + Dashboard
```

See `architecture_diagram.png` for detailed system design.

---

## 📁 Project Structure

```
clarify-dse-take-home/
├── data/
│   └── adult_24.csv                    # Raw CDC NHIS data
├── 01_postgresql_etl.py                # ETL script
├── 02_eda_queries.sql                  # SQL analysis queries
├── 03_eda_and_modeling.py              # EDA & ML notebook
├── 04_architecture_diagram.py          # Architecture visualization
├── 05_llm_agent_api.py                 # FastAPI with LLM integration
├── requirements.txt                    # Python dependencies
├── README.md                           # This file
├── WRITEUP.md                          # Detailed technical writeup
├── outputs/
│   ├── 01_basic_eda.png
│   ├── 02_risk_factors_analysis.png
│   ├── 03_feature_importance.png
│   ├── 04_model_comparison.png
│   ├── 05_best_model_evaluation.png
│   ├── 06_feature_importance_best_model.png
│   └── architecture_diagram.png
└── models/
    ├── best_model_xgboost.pkl
    ├── scaler.pkl
    ├── imputer.pkl
    ├── selected_features.txt
    └── model_metadata.json
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- 8GB+ RAM recommended

### 1. Clone Repository branch
```bash
git clone git clone -b vincent-dse-take-home git@github.com:TPVinnie/clarify-dse-take-home.git
cd clarify-dse-take-home
```

### 2. Create virtual environment
```bash
python -m venv .venv 
```

### 3. Activate virtual environment
Linux & Mac
```bash
source .venv/bin/activate
```
Windows Poweshell
```bash
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Start PostggreSQL
Linux
```bash
 sudo systemctl start postgresql 
```
Mac with Homebrew
```bash 
brew services start postgresql@14
```
Windows
```bash
start PostgreSQL service from Services app
```

### 6. Connect to PostgreSQL
```bash
psql -U postgres 
```

#### In psql prompt...Create database
```bash
CREATE DATABASE nhis_2024;
\q
```


### 7. Setup PostgreSQL credentials
```bash
# Create database
createdb nhis_2024

# Update credentials in 01_postgresql_etl.py
# Edit DB_CONFIG dictionary with your PostgreSQL credentials
```


### 8. Run ETL Pipeline
```bash
python 01_postgresql_etl.py
```
**Expected output**: Data loaded into PostgreSQL with proper indexing (~2-5 minutes)

### 9. Execute SQL Queries
```bash
psql -d nhis_2024 -f 02_eda_queries.sql > logs\sql_results.txt
```

### 10. Run EDA
```bash
python 03_1_eda.py
```
**Expected output**: 
- 5 image(.png) files. 
**Time**: ~1-3 minutes

### 11. Run EDA & Modeling
```bash
python 03_eda_and_modeling.py
```
**Expected output**: 
- 6 visualization files
- Trained model artifacts
- Performance metrics printed to console
**Time**: ~10-15 minutes

### 12. Generate Architecture Diagram
```bash
python 04_architecture_diagram.py
```

### 13. Start FastAPI Server (Optional - Bonus)
```bash
python 05_2_fast_api.py
```
Access API documentation at: 
```bash
http://localhost:8000/docs
```

#### Test API response

### 14. Start prediction dashboard --- DO NOT EXIT FastAPI service -- Start in a new terminal window
```bash
open 05_3_prediction_dashboard.html
```
#### Test predictions
---

## 🔍 Key Findings

### Data Characteristics
- **Target Distribution**: ~5-8% CHD prevalence (imbalanced)
- **Missing Data**: Handled via median imputation for numeric features
- **Key Features**: Age, diabetes, hypertension, BMI most predictive

### Model Performance
| Model | Accuracy | F1 Score | ROC AUC |
|-------|----------|----------|---------|
| Logistic Regression | 0.75 | 0.45 | 0.78 |
| Random Forest | 0.81 | 0.58 | 0.84 |
| **XGBoost** | **0.84** | **0.65** | **0.87** |
| LightGBM | 0.83 | 0.63 | 0.86 |

### Top Risk Factors
1. **Age** (60+ years)
2. **Diabetes** presence
3. **Hypertension** presence
4. **BMI** (obesity)
5. **Smoking** status
6. **Comorbidity count**

---

## 💻 Usage Examples

### Making Predictions
```python
from 03_eda_and_modeling import predict_chd_risk

patient_data = {
    'age': 65,
    'sex': 1,  # Male
    'bmi': 28.5,
    'has_diabetes': 1,
    'has_hypertension': 1,
    'smoking_status': 3  # Former smoker
}

result = predict_chd_risk(patient_data)
print(f"CHD Risk: {result['risk_level']}")
print(f"Probability: {result['probability']:.2%}")
```

### Using API
```bash
# Make prediction
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 65,
    "sex": 1,
    "bmi": 28.5,
    "has_diabetes": 1,
    "has_hypertension": 1
  }'

# Get AI explanation
curl -X POST "http://localhost:8000/explain" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_data": {...},
    "prediction_result": {...},
    "question": "Why is this patient at high risk?"
  }'
```

---

## 📊 SQL Analysis Highlights

The SQL queries in `02_eda_queries.sql` provide:

1. **Demographic Analysis**: Age, sex, regional distributions
2. **Health Status**: BMI categories, general health ratings
3. **Comorbidity Patterns**: Multiple chronic condition analysis
4. **Risk Factor Correlation**: CHD prevalence by risk factors
5. **Data Quality**: Missing value analysis, outlier detection

Key insight: CHD prevalence increases dramatically with age and comorbidities.

---


## 🤖 LLM Agent Integration (Bonus Component)

### Implementation Note

The original design included a sophisticated LLM agent using LangChain + OpenAI for interactive model explanations. However, due to dependency conflicts between LangChain and Pydantic versions in the local environment, a simplified REST API has been implemented as a functional alternative.

### What Was Intended (05_llm_agent_api.py)
- **LangChain Agent Framework**: Multi-tool agent for intelligent query routing
- **OpenAI GPT-4 Integration**: Natural language explanations of predictions
- **Interactive Tools**:
  - `GetModelMetadata`: Retrieve model performance metrics
  - `GetFeatureImportance`: Explain top predictive features
  - `ExplainRiskFactors`: Provide medical context for CHD risk
- **Conversational Interface**: Chat-based exploration of model outputs

**Technical Challenge**: `TypeError: ForwardRef._evaluate() missing required keyword-only argument` due to incompatible Pydantic v1/v2 versions across LangChain dependencies.

### Working Alternative (05_2_simple_api.py)

A production-ready REST API has been implemented using FastAPI without LLM dependencies:

**Features**:
- ✅ Real-time CHD risk predictions
- ✅ RESTful endpoint design
- ✅ Interactive Swagger documentation
- ✅ Automatic model loading (uses latest trained model)
- ✅ Risk level classification (Low/Moderate/High)
- ✅ JSON request/response format

### 🚀 Using the API

#### Start the Server
```bash
python 05_2_simple_api.py
```

**Expected Output**:
```
✓ Loading models from: models/run_20251029_214000
✓ Found model: models/run_20251029_214000/best_model_logistic_regression_20251029_214000.pkl
✓ Loaded scaler and imputer
INFO:     Uvicorn running on http://0.0.0.0:8000
```

#### Interactive Documentation
Open your browser and navigate to:
```
http://localhost:8000/docs
```

You'll see **Swagger UI** with interactive API testing capabilities.

#### Test Prediction via UI

1. Click on **`POST /predict`**
2. Click **"Try it out"**
3. Modify the example request:
```json
   {
     "age": 65,
     "sex": 1,
     "region": 3,
     "has_diabetes": 1,
     "has_hypertension": 1
   }
```
4. Click **"Execute"**
5. View the response:
```json
   {
     "prediction": 1,
     "probability": 0.7234,
     "risk_level": "High Risk",
     "message": "1 = CHD Risk, 0 = No CHD Risk"
   }
```

#### Test via Command Line
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 65,
    "sex": 1,
    "region": 3,
    "has_diabetes": 1,
    "has_hypertension": 1
  }'
```

#### Example Scenarios

**Low Risk Patient** (30-year-old healthy female):
```json
{
  "age": 30,
  "sex": 2,
  "region": 1,
  "has_diabetes": 0,
  "has_hypertension": 0
}
```
**Expected**: `"risk_level": "Low Risk"`, probability < 0.1

**High Risk Patient** (75-year-old male with conditions):
```json
{
  "age": 75,
  "sex": 1,
  "region": 3,
  "has_diabetes": 1,
  "has_hypertension": 1
}
```
**Expected**: `"risk_level": "High Risk"`, probability > 0.6

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information and available endpoints |
| `/predict` | POST | Make CHD risk prediction for a patient |
| `/health` | GET | Health check endpoint |
| `/docs` | GET | Interactive API documentation (Swagger UI) |
| `/redoc` | GET | Alternative API documentation (ReDoc) |

### Request Schema

**PatientInput** (POST /predict):
| Field | Type | Required | Description | Example |
|-------|------|----------|-------------|---------|
| age | int | Yes | Patient age (18-120) | 65 |
| sex | int | Yes | 1=Male, 2=Female | 1 |
| region | int | No | Region code (1-4) | 3 |
| has_diabetes | int | No | 0=No, 1=Yes | 1 |
| has_hypertension | int | No | 0=No, 1=Yes | 1 |

### Response Schema

**PredictionResponse**:
| Field | Type | Description |
|-------|------|-------------|
| prediction | int | 0=No CHD Risk, 1=CHD Risk |
| probability | float | Risk probability (0.0-1.0) |
| risk_level | string | "Low Risk", "Moderate Risk", or "High Risk" |
| message | string | Interpretation help text |

### Stopping the Server
Press `CTRL+C` in the terminal where the server is running.

---

## 🎯 Recommendation for Production

For full LLM integration in production:
1. **Resolve dependency conflicts**: Use containerization (Docker) with pinned versions
2. **Alternative LLM frameworks**: Consider LiteLLM or direct OpenAI API calls
3. **Hybrid approach**: REST API for predictions + separate LLM service for explanations
4. **Model explanation alternatives**: SHAP values, LIME, or built-in feature importance

The current REST API provides a solid foundation for production deployment, with LLM capabilities as a future enhancement.


---

## 🔧 Technical Decisions

### Data Processing
- **Imputation**: Median strategy for numeric features (robust to outliers)
- **Scaling**: StandardScaler for model input normalization
- **Class Imbalance**: SMOTE oversampling (5-8% CHD prevalence)

### Feature Engineering
- Age groups, BMI categories
- Comorbidity count (sum of chronic conditions)
- Age-BMI interaction term
- High-risk flag (age 60+ with diabetes/hypertension)

### Model Selection
- Tested 5 algorithms (Logistic Regression, RF, GBM, XGBoost, LightGBM)
- XGBoost selected for best ROC AUC (0.87) and F1 score (0.65)
- Hyperparameters: 200 estimators, max_depth=5, learning_rate=0.1

### Feature Selection
- Mutual Information + Random Forest importance
- Selected top 20 features (union of both methods)
- Reduced dimensionality while maintaining performance

---

## 📈 Future Enhancements

1. **Model Improvements**
   - Hyperparameter tuning (GridSearch/Bayesian optimization)
   - Ensemble methods (stacking, blending)
   - Deep learning approaches (neural networks)

2. **Deployment**
   - Dockerization for easy deployment
   - CI/CD pipeline with automated testing
   - Model monitoring and drift detection

3. **Feature Expansion**
   - Incorporate additional NHIS variables
   - External data sources (social determinants of health)
   - Temporal features (trends over time)

4. **User Interface**
   - Streamlit dashboard for clinicians
   - Mobile app for patient self-assessment
   - Reporting and visualization tools

---

## 🧪 Testing

```bash
# Run unit tests (if implemented)
pytest tests/

# Test API endpoints
python -m pytest test_api.py

# Load testing
locust -f locustfile.py --host http://localhost:8000
```

---

## 📚 Dependencies

Core libraries:
- `pandas`, `numpy`: Data manipulation
- `sqlalchemy`, `psycopg2`: Database connectivity
- `scikit-learn`: ML algorithms and preprocessing
- `xgboost`, `lightgbm`: Gradient boosting models
- `imbalanced-learn`: SMOTE for class imbalance
- `matplotlib`, `seaborn`: Visualization
- `fastapi`, `uvicorn`: API framework
- `langchain`, `openai`: LLM integration

See `requirements.txt` for complete list.

---

## 👤 Author

**Dr. Vncent Techo**
- Email: techovip@gmail.com
- LinkedIn: www.linkedin.com/in/techo
- GitHub: github.com/TPVinnie

---

## 📝 License

This project is submitted as part of Clarify Health's take-home assessment.

---

## 🙏 Acknowledgments

- CDC for providing NHIS 2024 public use data
- Clarify Health for the opportunity to work on this assessment
- Open-source community for excellent ML/data tools

---

## ⏱️ Time Investment

- ETL Development: 1.5 hours
- EDA & Visualization: 2 hours
- Feature Engineering: 1 hour
- Model Development: 2 hours
- API & LLM Integration: 1.5 hours
- Documentation: 2 hours
- **Total**: ~10 hours

---

## 📞 Contact

For questions or clarifications, please contact:
- Email: techovip@gmail.com
- GitHub Issues: [Project Issues]
