# 🚀 Customer Risk Alert Classification | Supervised Machine Learning Project

🎯 **Project Objective:**

Developed an end-to-end Supervised Machine Learning classification system to predict customer risk status based on demographic information, transaction activities, and credit behavior. The main objective was to identify High Risk customers accurately while minimizing False Negatives (missed high-risk customers).

📊 **Dataset Overview:**
- Total Records: 4,600
- Total Original Columns: 19
- Input Features Used: 17
- Training Data: 3,680 records (80%)
- Testing Data: 920 records (20%)
- Target Variable: `risk_status`
  - `0` → Low Risk
  - `1` → High Risk

The dataset includes customer demographics, employment information, annual income, credit scores, credit utilization, missed payments, transaction activities, account details, and debt information.

---

## 🧠 Project Implementation (Parts A–H)

### 📚 Part A: Conceptual Understanding (Theory)
Studied and documented the fundamental concepts of classification:
- Logistic Regression and its role in classification.
- Classification performance metrics and their importance.
- Type-I Error (False Positive) and Type-II Error (False Negative).
- Precision, Recall, F1-Score, True Positive Rate (TPR), and False Positive Rate (FPR).
- ROC Curve and AUC-ROC analysis.
- Class imbalance and its impact on classification models.

### 🧪 Part B: Dataset Understanding & Preparation
- Explored dataset structure, dimensions, data types, and statistical information.
- Identified input features and the target variable.
- Removed unnecessary customer identifier from model training.
- Converted transaction dates into a numerical feature (`days_since_last_transaction`).
- Checked missing values and duplicate records.
- Performed an 80:20 Train-Test Split using Stratified Sampling.
- Applied KNN Imputer for multivariate numerical missing-value imputation.
- Handled categorical missing values using Most Frequent Imputation.
- Implemented preprocessing pipelines to prevent data leakage.

### 📊 Part C: Baseline Classification Model
- Implemented Logistic Regression as the baseline classification model.
- Generated and interpreted the Confusion Matrix.
- Evaluated Accuracy, Precision, Recall, and F1-Score.
- Analyzed True Positives, True Negatives, False Positives, and False Negatives.
- Identified Type-I and Type-II errors in customer risk prediction.

### ⚖️ Part D: Handling Imbalanced Data
- Analyzed the impact of class imbalance on model performance.
- Compared majority and minority class distributions.
- Applied four class-balancing techniques:
  1. Under-Sampling
  2. Over-Sampling
  3. SMOTE (Synthetic Minority Over-sampling Technique)
  4. ADASYN (Adaptive Synthetic Sampling)
- Retrained classification models using balanced training data.
- Compared pre-balancing and post-balancing performance using Minority Class Recall, F1-Score, and AUC-ROC.

### 🌳 Part E: Tree-Based Classification Models
- Implemented Decision Tree Classifier.
- Analyzed overfitting by comparing training and testing performance.
- Implemented Random Forest Classifier.
- Compared Decision Tree and Random Forest based on Accuracy, Recall, F1-Score, and AUC-ROC.
- Evaluated model generalization and classification performance.

### ⚙️ Part F: Hyperparameter Tuning
- Applied RandomizedSearchCV to optimize Decision Tree and Random Forest hyperparameters.
- Used Stratified Cross-Validation and Recall as the optimization metric.
- Applied GridSearchCV for further fine-tuning of the selected model family.
- Identified the best hyperparameters through cross-validation.
- Compared tuned and untuned model performance.

### 📈 Part G: Model Evaluation & ROC Analysis
- Plotted and interpreted ROC Curves for all classification models.
- Calculated and compared AUC-ROC scores.
- Evaluated model performance at different classification thresholds.
- Compared models based on their ability to distinguish Low Risk and High Risk customers.
- Selected the final classification model based on business requirements, prioritizing High Risk Recall and minimizing False Negatives.

### 📋 Part H: Final Analysis & Reporting
- Prepared a comprehensive final model evaluation report.
- Generated model comparison tables and performance visualizations.
- Analyzed the impact of different class-balancing techniques.
- Evaluated business implications of False Positives and False Negatives.
- Saved the selected trained Machine Learning pipeline.
- Created a Streamlit application for interactive customer risk prediction.
- Prepared final conclusions and recommendations.

---

## 🏆 Final Model & Performance

**Selected Final Model: Logistic Regression**

The final model was selected based on its High Risk Recall and overall test performance.

| Evaluation Metric | Final Score |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1-Score | 100% |
| AUC-ROC | 1.000 |

**Final Confusion Matrix Analysis:**
- True Positives: 111
- False Negatives: 0
- False Positives: 0
- True Negatives: 809

### ⚖️ Class-Balancing Results

| Technique | Recall | F1-Score |
|---|---:|---:|
| Under-Sampling | 100% | 98.67% |
| Over-Sampling | 100% | 99.11% |
| SMOTE | 100% | 99.11% |
| ADASYN | 100% | 99.11% |

---

## 🛠️ Technologies & Libraries Used

**Programming Language:** Python

**Development Environment:** VS Code, Jupyter Notebook

**Libraries & Tools:**
- Pandas – Data manipulation and analysis
- NumPy – Numerical computations
- Matplotlib & Seaborn – Data visualization
- Scikit-learn – Machine Learning algorithms, preprocessing, evaluation, and hyperparameter tuning
- Imbalanced-learn – Handling imbalanced datasets
- Joblib – Saving trained Machine Learning models
- Streamlit – Interactive Machine Learning application

**Key Machine Learning Algorithms:**
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

**Key Techniques:**
- KNN Imputation
- Feature Engineering
- Stratified Train-Test Split
- Data Preprocessing Pipelines
- Under-Sampling & Over-Sampling
- SMOTE & ADASYN
- RandomizedSearchCV
- GridSearchCV
- Cross-Validation
- Confusion Matrix
- ROC Curve & AUC-ROC

---

## 💡 Key Learning Outcomes & Achievements

- Gained practical experience in an end-to-end Supervised Machine Learning workflow.
- Developed a strong understanding of Binary Classification.
- Learned to handle missing values and imbalanced datasets.
- Understood the importance of Recall and False Negative reduction in risk prediction.
- Implemented and compared multiple classification algorithms.
- Practiced hyperparameter optimization and cross-validation.
- Improved skills in model evaluation, visualization, and business interpretation.
- Developed an interactive Streamlit application for customer risk prediction.

## 🎯 Final Conclusion

Successfully completed an end-to-end Customer Risk Alert Classification project covering conceptual understanding, dataset preparation, preprocessing, baseline classification, class imbalance handling, tree-based models, hyperparameter tuning, ROC analysis, model evaluation, and interactive application development.

The project demonstrates the practical application of Supervised Machine Learning to customer risk prediction, with a strong focus on identifying High Risk customers and minimizing missed risk cases.
