import os
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import joblib
from typing import Tuple, Optional
import numpy as np
import pandas as pd

# Import theo cấu trúc flat (file config.py và utils_logger.py nằm cùng thư mục src)
from config import MODEL_PATH, RANDOM_STATE
from utils_logger import info

def train_model(features: pd.DataFrame) -> Tuple[Pipeline, float]:
    """
    Train a simple logistic regression pipeline.
    Returns pipeline and validation accuracy.
    """
    X = features.drop(columns=['target'])
    y = features['target'].astype(int)

    # simple time-based split: train 80%, test 20%
    split = int(len(X) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(random_state=RANDOM_STATE, max_iter=200))
    ])
    pipe.fit(X_train, y_train)
    acc = pipe.score(X_test, y_test)
    info(f"Trained LogisticRegression, test accuracy={acc:.4f}")
    # save model
    joblib.dump(pipe, MODEL_PATH)
    info(f"Saved model to {MODEL_PATH}")
    return pipe, acc

def load_model(path: str = None) -> Optional[Pipeline]:
    p = path or MODEL_PATH
    if not os.path.exists(p):
        return None
    model = joblib.load(p)
    info(f"Loaded model from {p}")
    return model

def predict_latest(model: Pipeline, features: pd.DataFrame) -> Tuple[float, int]:
    """
    Predict probability and class for last row in features.
    Returns (prob_up, class)
    """
    if model is None:
        raise ValueError("model is None")
    X = features.drop(columns=['target'])
    last = X.iloc[[-1]]
    prob = float(model.predict_proba(last)[0][1])
    cls = int(prob >= 0.5)
    return prob, cls