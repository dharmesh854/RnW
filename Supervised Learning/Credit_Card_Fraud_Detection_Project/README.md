# Credit Card Fraud Detection — Supervised Learning

This project detects fraudulent card transactions using imbalanced classification and threshold optimisation.

## Files
- `FraudDetection_SupervisedLearning.ipynb` — full practical notebook (Steps 1–8).
- `fraud_detection_model.pkl` — saved preprocessing + tuned XGBoost pipeline with `fraud_threshold_`.
- `summary_report.md` — business summary and cost-benefit analysis.
- `requirements.txt` — Python dependencies.
- `creditcard.csv` — place the original Kaggle dataset in this same folder before running the notebook.

## Dataset
[Kaggle — Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

## Run
```bash
pip install -r requirements.txt
jupyter notebook
```
Open `FraudDetection_SupervisedLearning.ipynb` and run all cells from top to bottom. The notebook uses a 50,000-row working sample and keeps all fraud rows in that sample.

## Model threshold
The saved pipeline stores its selected F1-optimal decision threshold in `fraud_threshold_`. Use `predict_proba()` and compare the fraud probability with that threshold for the final label.

## Notes
The dataset is not included in this bundle because it is a separate large source file. Keep `creditcard.csv` beside the notebook. The saved model was trained on the supplied dataset sample; results can vary if the data or sampling changes.
