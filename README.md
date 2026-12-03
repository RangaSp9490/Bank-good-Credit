# Bank GoodCredit – Credit Risk Prediction (PR-0015)

## Project description

This project develops a machine-learning workflow for predicting whether a credit-card customer has good or bad credit history. It combines customer demographics, account history, and credit-enquiry history to predict `Bad_label`, where `0` represents good credit and `1` represents bad credit or higher default risk.

The notebook performs data loading, cleaning, feature engineering, exploratory analysis, preprocessing, model comparison, hyperparameter tuning, ROC-AUC/Gini evaluation, KS analysis, decile ranking, and feature-importance analysis. It compares Logistic Regression, Decision Tree, Random Forest, Extra Trees, and Gradient Boosting models.

The repository includes synthetic demonstration CSV files so the notebook can run without access to the original private banking database. Results generated from these files are for technical demonstration only and must not be interpreted as real banking performance.

Open `Bank_GoodCredit_PR0015_Complete.ipynb` in Jupyter or VS Code. The notebook preserves the source tables `Cust_Account`, `Cust_Enquiry`, and `Cust_Demographics`, predicts `Bad_label`, and computes all metrics from runtime data.

## MySQL

Set these environment variables before launching Jupyter: `GOODCREDIT_DB_HOST`, `GOODCREDIT_DB_PORT` (optional; default 3306), `GOODCREDIT_DB_NAME`, `GOODCREDIT_DB_USER`, and `GOODCREDIT_DB_PASSWORD`. The notebook reads the three required tables and never stores a password.

## CSV fallback

If MySQL is unavailable, set `GOODCREDIT_ACCOUNT_CSV`, `GOODCREDIT_ENQUIRY_CSV`, and `GOODCREDIT_DEMOGRAPHICS_CSV` to the three local CSV files. The demographics CSV must contain `Bad_label`; all files must contain a customer identifier named `customer_no` or a documented equivalent.

## Run

Install dependencies with `pip install -r requirements.txt`, launch Jupyter, and execute the notebook from top to bottom. Outputs are written to `artifacts/`: the fitted Joblib model, preprocessing pipeline, metadata JSON, feature-importance CSV, and decile-analysis CSV. XGBoost is optional at runtime; the notebook continues with the five core scikit-learn models if it cannot be imported.

The bundled demo data is synthetic and does not contain real customer information. Replace it with authorized source data for any genuine analysis. The notebook does not decode `paymenthistory1` or `paymenthistory2` without documented encoding rules.
