# Unsupervised Learning — PR 1: Mall Customer Segmentation

## Project Overview
This project explores mall customer groups using three unsupervised learning algorithms: K-Means, Agglomerative Hierarchical Clustering and DBSCAN.

## Dataset
- File: `Mall_Customers.csv`
- Source: [Mall Customer Segmentation Dataset — Kaggle](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python)
- 200 customer records and 5 original columns.

## **📌 Task-by-Task Summary**

### **1️⃣ Data Loading & Exploratory Data Analysis (EDA) 🔍**

- Imported the required Python libraries and loaded the dataset using Pandas.
- Checked dataset shape, columns, data types and statistical information.
- Renamed columns and removed the unnecessary `CustomerID` column.
- Encoded the Gender column into numerical values.
- Created Histograms, Pairplots and Correlation Heatmaps to understand data distributions and relationships.

### **2️⃣ Feature Selection & Scaling ⚙️**

- Selected `Annual_Income` and `Spending_Score` for customer segmentation.
- Applied **StandardScaler** to standardise numerical features.
- Prepared the data for distance-based clustering algorithms.

### **3️⃣ K-Means Clustering 🎯**

- Used the **Elbow Method** and Silhouette Score to explore the suitable number of clusters.
- Trained the K-Means model and assigned customers to different groups.
- Visualised clusters and their centroids using scatter plots.
- Created a cluster profile table to understand customer characteristics.

### **4️⃣ Agglomerative Hierarchical Clustering 🌳**

- Applied Hierarchical Clustering using Ward Linkage.
- Created a Dendrogram to understand the hierarchical grouping process.
- Trained and visualised the Agglomerative Clustering model.
- Compared its clustering results with K-Means.

### **5️⃣ DBSCAN Clustering 🔎**

- Applied DBSCAN to identify density-based customer groups.
- Used a 4-Nearest Neighbour distance plot to estimate the `eps` parameter.
- Tested different `eps` and `min_samples` combinations.
- Identified clusters and noise points.
- Visualised and compared DBSCAN results with other algorithms.

### **6️⃣ Model Evaluation & Algorithm Comparison 📈**

Evaluated and compared all three clustering algorithms using:

- **Silhouette Score:** Measures cluster separation.
- **Davies-Bouldin Index:** Measures cluster similarity.
- **Calinski-Harabasz Index:** Evaluates cluster separation and compactness.

Also analysed cluster profiles and identified meaningful customer segments for business decisions.

### **7️⃣ Business Insights & Final Documentation 💡**

- Identified customer groups based on income and spending behaviour.
- Suggested targeted marketing strategies for different customer segments.
- Organised the notebook with proper Markdown headings, code, outputs and interpretations.
- Prepared `requirements.txt` and `README.md`.
- Prepared the notebook for HTML export and final project submission.

## **🛠️ Technologies & Libraries Used**

- 🐍 **Python** – Programming
- 🐼 **Pandas & NumPy** – Data manipulation and numerical operations
- 📊 **Matplotlib & Seaborn** – Data visualisation
- 🤖 **Scikit-learn** – Machine Learning and model evaluation
- 🌳 **SciPy** – Hierarchical Clustering and Dendrogram
- 📓 **Jupyter Notebook** – Project development

## **💡 Key Business Insights**

The customer segments can help mall management create more effective marketing strategies:

- 💎 **High Income – High Spending:** Premium memberships and VIP rewards.
- 🎯 **High Income – Low Spending:** Personalised offers to increase engagement.
- 🛍️ **Low Income – High Spending:** Loyalty points and attractive rewards.
- 💰 **Low Income – Low Spending:** Affordable deals and seasonal discounts.

## **🏆 Learning Outcomes**

Through this project, I gained practical knowledge of:

- Exploratory Data Analysis and Feature Scaling.
- K-Means, Hierarchical and DBSCAN Clustering.
- Elbow Method, Dendrogram and Silhouette Analysis.
- Clustering performance evaluation and visualisation.
- Customer segmentation and business insight generation.

🎉 Successfully Completed

**Project:** Mall Customer Segmentation\
**Module:** Unsupervised Learning\
**Algorithms:** K-Means, Agglomerative Hierarchical Clustering & DBSCAN

🚀 This project strengthened my understanding of Unsupervised Machine Learning and how clustering techniques can discover hidden patterns in customer data to support real-world business decisions.rn and SciPy.

