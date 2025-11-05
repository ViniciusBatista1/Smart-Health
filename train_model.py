# train_model.py
# Treina um IsolationForest com dados normais

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
import sys

if len(sys.argv) < 2:
    print("Uso: python train_model.py dataset_normal.csv")
    exit()

csv_path = sys.argv[1]
df = pd.read_csv(csv_path)

X = df[["ir","red","hr","spo2"]].fillna(0).values

model = IsolationForest(
    n_estimators=100,
    contamination=0.01,
    random_state=42
)

model.fit(X)
joblib.dump(model, "isoforest_model.joblib")

print("✅ Modelo treinado e salvo!")
