# Vendor Invoice Intelligence System 
**Freight Cost Prediction & Invoice Risk Flaggin**

## 📌 Table of Contents

- <a href="#project-overview">Project Overview</a>
- <a href="#business-objectives">Business Objectives</a>
- <a href="#data-sources">Data Sources</a>
- <a href="#exploratory-data-analysis">Exploratory Data Analysis</a>
- <a href="#models-used">Models Used</a>
- <a href="#evaluation-metrics">Evaluation Metrics</a>
- <a href="#application">Application</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#how-to-run-this-project">How to Run this Project</a>
- <a href="#author-contact">Author & Contact</a>
----

<h2><a class="anchor" id="project-overview"></a>📌 Project Overview</h2>

This project implements an **end-to-end machine learning system** designed to support finance teams by:

1. **Predicting expected freight cost** for vendor invoices.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost freight, or operational patterns.

-------

<h2><a class="anchor" id="business-objectives"></a>🎯 Business Objectives</h2>

1. **Freight cost Prediction(Regression)**

**objective**
Predict the expected freight cost for a vendor invoice using quantity, invoice, value and historical behavior.

Why it matters: 
* Freight is non-trivial component of landed cost.
* Poor freight estimation impacts margin analysis and budgeting.
* Early prediction improves procurement planning and vendor negotiation. 

 ![Freight cost Prediction](images/Freight_cost_prediction.png)

2. Invoice Risk Flagging(Classification)

**objective**
Predict whether a vendor invoice should be flagged for manual approval due to abnormal cost, freight, or delivery patterns.

Why it matters:
* manual invoice review does not scale.
* Finacial leakage often occurs in large or complex invoice.
* Early risk detection improves audit efficiency and operational control.

 ![Invoice Manual Approval Flag](images/Invoice_Manual_approval_flag.png)
---

<h2><a class="anchor" id="data-sources"></a>🗄️ Data Sources</he>

Data is stored in a relational SQLite databased(inventory.db) with the following tables:

* vendor_invoice - Invoice-level financial and timing data
* purchases -Item-level purchase details
* purchase_prices - Reference purchase prices
* begin_inventory, end_inventory - Inventory snapshorts 

SQL aggreation is used to generate invoice-level features.

---

<h2><a class="achnor" id="exploratory-data-analysis"></a>📊 Exploratory-Data-Analysis</h2>

EDA focuses on business-driven questions, such as:

* Do flagged invoices have higher financial exposure?
* Does freight scale linearly with quantity?
* Does freight cost depend on quantity?

statics test(t-test) are used to confirm that flagged invoices differ meaningfully form normal invoices.

---

<h2><a class="achnor" id="models-used"></a>🤖 Models Used</h2>

**Regression (Freight Prediction)**

* Linear Regression (baseline)
* Descision Tree Regressor 
* Random Forest Regressor (final model)

**Classificition (Invoice Flagging)**

* Logistic Regression (baseline) 
* Descision Tress Classifier
* Random Forest Classifier (final model with GridSeachCV)

Hyperparameter tuning is performed using GridSearchCV F1-score to handle class imbalance.

<h2><a class="achnor" id="evaluation-metrics"></a>📊 Evaluation Metrics<h2>

Freight Prediction

* MAE
* RMSE 
* R2 Score 

Invoice Flagging

* Accuracy 
* Precision, Recall, F1-Score
* Classification report
* Feature importance analysis

---
<h2><a class="achnor" id="application"></a>🖥️ End to End Application<h2>

A Streamlit application demonstrates the complete pipline:

* Input invoice deatils
* Predict expected freight 
* Flag invoices in real time
* Provide human-readable explanations

---

<h2><a class="achnor" id="how-to-run-this-project"></a>How to run this Project<h2>

 1. Clone the repository:
 ```bash
 git clone https://github.com/yourusername/vendor-performance-analysis.git
 ``` 

 2. Train and Save Best Fit Models:
 ```bash
 Python freight_cost_prediction/train.py
 python invoice_flagging/train.py
 ``` 

 3. Test Models:
 ```bash
 python inference/predict_fregith.py
 python inference/predict_invoice.py
 ```

 4. Open Application:
 ```bash
 streamlit run app.py
 ```
 ---

 <h2><a class="achnor" id="author-contact"></a><Author & contact>

  **Abhishek Bhavikatti** 
  - Data Analyst 
  - 📧 Email: bhavikattiabhishek07@gmail.com
  - 🔗 [LinkedIn](www.linkedin.com/in/abhishek-bhavikatti-93a482231)