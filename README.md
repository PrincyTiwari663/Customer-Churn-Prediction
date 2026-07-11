Project Title: Customer Churn Prediction using Machine Learning

About the Project:
Customer churn is a common problem faced by telecom companies. Losing customers affects business growth, so predicting which customers are more likely to leave can help companies take better retention decisions.

In this project, I built a machine learning model that predicts whether a telecom customer will churn or continue using the service. I used the IBM Telco Customer Churn dataset and created a complete machine learning workflow starting from data cleaning to model deployment.

The project includes data analysis, preprocessing, model training, evaluation, and a Streamlit web application for making predictions.

Problem Statement:
The objective of this project is to predict customer churn based on customer information such as demographics, services used, contract details, and billing information.

This is a binary classification problem where:
0 - Customer will stay
1 - Customer will churn

Dataset: I used the IBM Telco Customer Churn Dataset for this project.
The dataset contains information about telecom customers including:
1.Personal details
2.Services subscribed
3.Contract information
4.Payment details
5.Monthly charges
6.Customer churn status

Features Used:
1.Gender
2.Senior Citizen
3.Partner
4.Dependents
5.Tenure Months
6.Internet Service
7.Contract
8.Paperless Billing
9.Payment Method
10.Monthly Charges
11.Total Charges

Target Column: Churn Label

Tools and Libraries Used:
1.Python
2.Pandas
3.NumPy
4.Matplotlib
5.Scikit-learn
6.Streamlit
7.Joblib
8.Jupyter Notebook
  
Project Steps:
1. Data Cleaning
In this step, I prepared the dataset for machine learning:
- Removed unnecessary columns
- Checked missing values
- Converted data types where required
- Selected important features
  
2. Exploratory Data Analysis
I analyzed different factors affecting customer churn using visualizations.
Some analysis performed:
- Churn distribution
- Effect of contract type on churn
- Internet service analysis
- Payment method analysis
- Monthly charges comparison
- Relationship between tenure and churn

3. Data Preprocessing
Since the dataset contains both numerical and categorical features, preprocessing was performed using:
- OneHotEncoder for categorical variables
- ColumnTransformer for combining transformations
- Machine learning pipeline for smooth training and prediction

Model Used:
I trained a:
Random Forest Classifier
The model pipeline includes:
1. Data preprocessing
2. Feature encoding
3. Random Forest model training

Model Performance:
The model achieved the following results:
| Metric | Score |
| Accuracy | 79.06% |
| ROC-AUC Score | 0.83 |
| Precision | 63% |
| Recall | 53% |
| F1 Score | 57% |

Confusion Matrix:
| Predicted Stay | Predicted Churn |
| Actual Stay | 917 | 118 |
| Actual Churn | 177 | 197 |

Streamlit Application:
I also created a Streamlit web application where users can enter customer details and get churn predictions instantly.
The application provides:
- Prediction result
- Probability of churn
- Customer retention prediction

Input details include:
- Customer demographics
- Contract information
- Internet service
- Payment details
- Monthly charges
- Total charges
  
Project Structure:
Customer-Churn-Prediction/
── data/Telco_customer_churn.csv
── models/ customer_churn_pipeline.pkl
── notebook/customer_churn.ipynb
── app.py
── requirements.txt
── README.md
── .gitignore
