import numpy as np
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.read_csv("data/synthetic/loans.csv")

CAT = ["sector"]
NUM = ["loan_amount_npr", "ltv", "interest_rate", "tenor_months",
       "prior_delinquencies", "dpd", "gdp_growth", "cpi_yoy"]
TARGET = "default_12m"

# Time-based split (random split होइन)
train = df[df.year <= 2023]
test = df[df.year > 2023]


def ks_stat(y, score):
    fpr, tpr, _ = roc_curve(y, score)
    return float(np.max(tpr - fpr))


def psi(expected, actual, bins=10):
    """Population Stability Index: <0.1 स्थिर, 0.1-0.25 सतर्क, >0.25 ठूलो परिवर्तन"""
    cuts = np.quantile(expected, np.linspace(0, 1, bins + 1))
    cuts[0], cuts[-1] = -np.inf, np.inf
    e = np.histogram(expected, cuts)[0] / len(expected)
    a = np.histogram(actual, cuts)[0] / len(actual)
    e, a = np.clip(e, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - e) * np.log(a / e)))


def make_pipe(model, scale):
    num = StandardScaler() if scale else "passthrough"
    pre = ColumnTransformer([
        ("num", num, NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT),
    ])
    return Pipeline([("pre", pre), ("clf", model)])


models = {
    "logistic": make_pipe(LogisticRegression(max_iter=1000, class_weight="balanced"), True),
    "gbm": make_pipe(HistGradientBoostingClassifier(
        max_depth=4, learning_rate=0.05, class_weight="balanced", random_state=42), False),
}

scores = {}
for name, pipe in models.items():
    pipe.fit(train[CAT + NUM], train[TARGET])
    s = pipe.predict_proba(test[CAT + NUM])[:, 1]
    scores[name] = s
    auc = roc_auc_score(test[TARGET], s)
    print(f"{name:9s} AUC={auc:.3f}  Gini={2*auc-1:.3f}  KS={ks_stat(test[TARGET], s):.3f}")

train_s = models["gbm"].predict_proba(train[CAT + NUM])[:, 1]
print(f"PSI (score drift, train vs test) = {psi(train_s, scores['gbm']):.4f}")

joblib.dump(models["gbm"], "models/npl_gbm.joblib")
print("मोडल सुरक्षित: models/npl_gbm.joblib")