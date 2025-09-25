import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import joblib
import os
from features import lexical_transform  # ✅ imported from features.py

# Paths
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "Data", "urls.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "phish_detector.joblib")

# Load dataset
df = pd.read_csv(DATA_PATH)
X = df["url"].astype(str).values
y = df["label"].astype(int).values

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)

# Feature transformers
lex_transform = FunctionTransformer(lexical_transform, validate=False)
tfidf = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), max_features=2000)

# Combine features
features = FeatureUnion([
    ("lex", Pipeline([("lex", lex_transform), ("scale", StandardScaler())])),
    ("tfidf", Pipeline([("tfidf", tfidf)])),
])

# Pipeline with classifier
pipeline = Pipeline([
    ("features", features),
    ("clf", LogisticRegression(max_iter=1000)),
])

# ✅ Train model
pipeline.fit(X_train, y_train)

# ✅ Evaluate
y_pred = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:, 1]

print("Classification report:\n", classification_report(y_test, y_pred))
print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
print("ROC AUC:", roc_auc_score(y_test, y_proba))

# ✅ Save model
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
joblib.dump(pipeline, MODEL_PATH)
print(f"✅ Model saved to {MODEL_PATH}")
