"""
Pakistani Student Performance - Model Training Script
Trains classifiers on the Pakistani student dataset and saves the best pipeline.
Run this to regenerate ml/*.joblib files.
"""

import pandas as pd
import numpy as np
import os, warnings
warnings.filterwarnings("ignore")

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import LabelEncoder, StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE      = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE, "student-pk.csv")
OUT_DIR   = os.path.join(BASE, "..", "ml")
os.makedirs(OUT_DIR, exist_ok=True)

# ── Load & engineer dataset ───────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH)
print(f"Loaded {len(df)} rows, {df.shape[1]} columns.")

# Label: Pakistani grading — marks out of 20
# good  >= 14  (70%+)   => distinction/A grade
# fair   9-13  (45-69%) => pass/B-C grade
# poor  < 9             => fail/at-risk
def grade_label(g3):
    if g3 >= 14:  return "good"
    elif g3 >= 9: return "fair"
    else:          return "poor"

df["final_grade"] = df["G3"].apply(grade_label)
print("Grade distribution:\n", df["final_grade"].value_counts())

# ── Features ─────────────────────────────────────────────────────────────────
NUMERIC_FEATURES = ["age", "Medu", "Fedu", "traveltime", "studytime",
                    "failures", "famrel", "freetime", "goout", "Dalc",
                    "Walc", "health", "absences", "G1", "G2"]

CAT_FEATURES = ["school", "gender", "address", "famsize", "Pstatus",
                "Mjob", "Fjob", "reason", "guardian", "schoolsup",
                "famsup", "paid", "activities", "nursery", "higher",
                "internet", "romantic", "subject"]

FEATURE_COLS = NUMERIC_FEATURES + CAT_FEATURES

X = df[FEATURE_COLS].copy()
y_raw = df["final_grade"].values

le = LabelEncoder()
y = le.fit_transform(y_raw)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ── Preprocessing pipeline ────────────────────────────────────────────────────
num_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler",  StandardScaler()),
])
cat_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("ohe",     OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
])
preprocessor = ColumnTransformer([
    ("num", num_transformer, NUMERIC_FEATURES),
    ("cat", cat_transformer, CAT_FEATURES),
])

# ── Train & compare models ────────────────────────────────────────────────────
models = {
    "LogisticRegression":    LogisticRegression(max_iter=1000, random_state=42),
    "DecisionTree":          DecisionTreeClassifier(random_state=42),
    "RandomForest":          RandomForestClassifier(n_estimators=100, random_state=42),
    "GradientBoosting":      GradientBoostingClassifier(random_state=42),
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
best_name, best_score, best_model = None, 0, None

print("\n── Cross-validation results ─────────────────────────────────────")
for name, clf in models.items():
    pipe = Pipeline([("pre", preprocessor), ("clf", clf)])
    scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="accuracy")
    mean_score = scores.mean()
    print(f"  {name:25s}  acc={mean_score:.4f}  ±{scores.std():.4f}")
    if mean_score > best_score:
        best_score, best_name = mean_score, name
        best_model = pipe

print(f"\nBest model: {best_name}  ({best_score:.4f})")

# ── Fit best on all training data ─────────────────────────────────────────────
best_model.fit(X_train, y_train)

# ── Evaluate on test set ──────────────────────────────────────────────────────
y_pred = best_model.predict(X_test)
print("\n── Test Set Report ──────────────────────────────────────────────")
print(classification_report(y_test, y_pred, target_names=le.classes_))

# ── Save artifacts ────────────────────────────────────────────────────────────
joblib.dump(best_model,  os.path.join(OUT_DIR, "student_grade_model.joblib"))
joblib.dump(le,          os.path.join(OUT_DIR, "grade_label_encoder.joblib"))
joblib.dump(FEATURE_COLS, os.path.join(OUT_DIR, "model_feature_columns.joblib"))

print(f"\nSaved 3 artifacts to {OUT_DIR}/")
print("  student_grade_model.joblib")
print("  grade_label_encoder.joblib")
print("  model_feature_columns.joblib")
