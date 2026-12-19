# 📩 Message Intelligence System – Supervised Learning

### 🎯 Project Overview
Developed a **Message Intelligence System** using Supervised Machine Learning to automatically classify incoming digital messages into two categories: **Legitimate (0)** and **Spam (1)**. The project focuses on understanding probability concepts and implementing, evaluating, and comparing different classification algorithms.

### 📊 Part A: Probability & Conceptual Foundation
- Studied Conditional Probability and Bayes' Theorem.
- Understood the assumptions and working principles of the Naive Bayes Classifier.
- Explored K-Nearest Neighbors (KNN) and Support Vector Machine (SVM).
- Compared distance-based, probabilistic, and margin-based classification approaches.

### 🧹 Part B: Dataset Understanding & Preparation
- Loaded and explored the **5,200-record Message Intelligence Dataset**.
- Identified input features and the target variable (`spam_label`).
- Analyzed message-related features, including message length, word count, URLs, special characters, keyword scores, sender activity, account age, and time-based information.
- Performed data preprocessing, handled missing values, and applied feature scaling where required.
- Divided the dataset into training and testing sets.

### 📍 Part C: K-Nearest Neighbors (KNN)
- Implemented the KNN classification algorithm.
- Experimented with different K values to understand their impact on predictions.
- Analyzed different distance metrics and their influence on classification.
- Identified incorrectly classified messages and studied KNN's prediction behavior.

### ⚙️ Part D: Support Vector Machine (SVM)
- Implemented SVM using Linear and RBF/Polynomial kernels.
- Studied decision boundaries, margin separation, and support vectors.
- Evaluated how different kernels influence classification performance.
- Compared SVM results with the KNN classifier.

### 🧮 Part E: Naive Bayes & Probability
- Implemented the Naive Bayes classification algorithm.
- Manually calculated conditional probabilities for sample messages.
- Applied Bayes' Theorem to understand spam and legitimate message probabilities.
- Compared theoretical probability calculations with actual model predictions.

### 📈 Part F: Model Comparison & Evaluation
- Evaluated KNN, SVM, and Naive Bayes using:
  - Accuracy
  - Precision
  - Recall
  - F1 Score
- Compared the overall performance of all three classifiers.
- Analyzed which models are more suitable for achieving high precision and high recall.
- Studied the trade-offs between different classification approaches.

### 📝 Part G: Final Analysis & Reporting
- Summarized the strengths and weaknesses of each classification algorithm.
- Analyzed the impact of probability assumptions in Naive Bayes.
- Compared model interpretability and predictive performance.
- Prepared final conclusions and business recommendations for real-world message security applications.

### 🌐 Practical Implementation & Deployment
- Completed the practical implementation in a Jupyter Notebook.
- Created model evaluation results and visualizations with interpretations.
- Developed a Streamlit application for interactive spam message classification.
- Prepared project documentation, source code, and supporting files for GitHub submission.


**✨ Final Outcome:** Successfully completed the Message Intelligence System by combining probability theory, three supervised classification algorithms, model evaluation, and an interactive application to demonstrate automated Spam vs. Legitimate message detection.

**🛠️ Technologies:** Python | Pandas | NumPy | Matplotlib | Seaborn | Scikit-learn | Jupyter Notebook | Streamlit
