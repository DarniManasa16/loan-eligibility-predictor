# 🏦 Loan Eligibility Predictor

A Machine Learning–based web application that predicts whether a loan application will be **approved or rejected**, along with the **approval probability**, based on applicant financial and personal details.

---

## 🚀 Live Demo

🔗 (Add your deployed Render link here after deployment)

---

## 📌 Project Overview

The Loan Eligibility Predictor is a classification-based machine learning system designed to assist in loan approval decision-making.

The model is trained using historical loan application data and predicts the likelihood of loan approval using key applicant features such as:

- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Term
- Credit History
- Employment Status
- Property Area
- Education Level
- Marital Status
- Number of Dependents

The application provides:
- Loan Approval / Rejection Status  
- Approval Probability (%)

---

## 🛠 Tech Stack

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Logistic Regression
- Pandas
- NumPy
- Pickle (Model Serialization)

### Frontend
- HTML
- CSS
- Jinja2 Templates

### Tools
- VS Code
- Git & GitHub
- Render (Deployment)

---

## ⚙️ Features

- Handles missing values
- Encodes categorical variables
- Logistic Regression model training
- Real-time prediction using Flask
- Displays approval probability
- Clean and responsive UI

---

## 🧠 Machine Learning Pipeline

1. Load dataset (Analytics Vidhya Loan Prediction Dataset)
2. Handle missing values (mode/median imputation)
3. Convert categorical variables to numerical format
4. Split dataset (Train/Test)
5. Train Logistic Regression classifier
6. Evaluate model accuracy (~78%)
7. Serialize model using Pickle
8. Deploy model via Flask web interface

---

## 📊 Model Details

- Algorithm: Logistic Regression  
- Problem Type: Binary Classification  
- Accuracy: ~78%  
- Dataset: Analytics Vidhya Loan Prediction Dataset  
- Output: Approval Status + Probability Score  

Logistic Regression was selected because:
- It performs well on structured tabular data
- It provides probability output (useful in risk assessment)
- It is simple and interpretable

---

## 🖥 Application Workflow

User enters loan details →  
Flask receives input →  
Data is encoded →  
Model predicts →  
Result + Probability displayed on UI  

---

## 💻 How to Run Locally

1. Clone the repository:
   git clone https://github.com/DarniManasa16/loan-eligibility-predictor.git

2. Navigate into the project folder:
   cd loan-eligibility-predictor

3. Create a virtual environment:
   python -m venv venv

4. Activate the environment (Windows):
   venv\Scripts\activate

5. Install dependencies:
   pip install -r requirements.txt

6. Run the application:
   python app.py

7. Open your browser and go to:
   http://127.0.0.1:5000

---

## 🌍 Deployment

The project can be deployed using Render:

- Push code to GitHub
- Connect repository to Render
- Build Command:
  pip install -r requirements.txt
- Start Command:
  python app.py

---

## 🚀 Future Improvements

- Feature scaling (StandardScaler)
- Try advanced models (Random Forest, XGBoost)
- Add database for logging predictions
- Add authentication system
- Improve UI with modern frontend framework
- Add EMI calculator

---

## 👩‍💻 Author

Darni Manasa  
Computer Science Student  

---

⭐ If you like this project, consider giving it a star.