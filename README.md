AI-Based Solar Energy Generation Predictor  - A Machine Learning + Streamlit Dashboard Project
Project Overview:
This project predicts **solar plant AC power generation** using machine learning models trained on historical **weather and generation data** from two solar plants.  

The solution includes:

✔️ Cleaned and merged dataset  
✔️ Machine learning model training & evaluation  
✔️ Random Forest model with **R² = 0.84**  
✔️ Interactive **Streamlit dashboard** for real-time predictions  
✔️ Exported `.pkl` model for deployment  

This project is submitted as part of the **AICTE Shell Sustainable Energy Internship (2025)**.

Tasks Completed:

### ✔️ Loaded raw generation & weather data  
- Plant_1_Generation  
- Plant_1_Weather  
- Plant_2_Generation  
- Plant_2_Weather

### ✔️ Merged datasets  
- Matched on `DATE_TIME` and `SOURCE_KEY`  
- Added synthetic `PLANT_ID` column  
- Removed missing & duplicate rows

### ✔️ Final dataset shape  
- `136,476 rows × 8 columns`  
Ready for ML training.

## Model Training & Evaluation:

### 🔧 Features Used  
- Ambient Temperature  
- Module Temperature  
- Irradiation  
- Hour  
- Day  
- Month

### 🎯 Target  
- **AC Power (kW)**
  
 ### 🧪 Models Tried  
| Model | R² Score |
|-------|----------|
| Linear Regression | ~0.70 |
| **Random Forest Regressor** | **0.84 ✔️ Best** |

### 📊 Visualizations  
- Actual vs Predicted Scatter Plot  
- Error Analysis  
- Feature Importance (optional for report)

- ## 🖥️ Streamlit Dashboard  
A full interactive dashboard to predict AC power given environmental conditions.

### 🔗 How to run the app:
```bash
streamlit run app.py
```

## 🌟 Dashboard Features:
-Sliders + input fields for:
-Ambient Temperature
-Module Temperature
-Irradiation
-Hour / Day / Month
-Predict button
-Outputs predicted AC power in kW
-Dark-themed clean UI

📦 Model Export:
The trained model is saved as: solar_power_model.pkl and this file is loaded inside app.py using joblib for real-time predictions.

📝 Key Results:
📈 R² Score: 0.84
⚡ Random Forest outperforms Linear Regression
🔍 Strong correlation between irradiation and power

🚀 Future Improvements
If extended, this project could add:
-Real-time API integration (OpenWeather API)
-Plant performance anomaly detection
-Multi-step future forecasting using LSTM
-Live dashboard deployment on Streamlit Cloud / HuggingFace

Dataset: Kaggle
ML Frameworks: Scikit-learn, Pandas, Numpy
UI: Streamlit
