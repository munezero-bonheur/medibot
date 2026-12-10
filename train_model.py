
import pandas as pd
import joblib
import json

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Project paths
BASE_DIR = Path(__file__).resolve().parent

TRAIN_FILE = BASE_DIR / "intents.csv"
TEST_FILE = BASE_DIR / "data" / "test_data.csv"
MODEL_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"

MODEL_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# Load datasets
train_data = pd.read_csv(TRAIN_FILE)
test_data = pd.read_csv(TEST_FILE)

# Validate datasets
required_columns = {"text", "intent"}

if not required_columns.issubset(train_data.columns):
    raise ValueError("Training CSV must contain text and intent columns.")

if not required_columns.issubset(test_data.columns):
    raise ValueError("Test CSV must contain text and intent columns.")

if train_data.isnull().any().any() or test_data.isnull().any().any():
    raise ValueError("Dataset contains empty values.")

if train_data["intent"].nunique() < 5:
    raise ValueError("At least five different intents are required.")

print("\nMediBot Intent Classification Training")
print("=" * 45)

print("Training examples:", len(train_data))
print("Test examples:", len(test_data))
print("Intent categories:", train_data["intent"].nunique())

# Build NLP pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            strip_accents="unicode",
            ngram_range=(1, 2),
            sublinear_tf=True
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        )
    )
])

# Train model
print("\nTraining classifier...")

model.fit(
    train_data["text"].astype(str),
    train_data["intent"]
)

# Evaluate using fixed test set
predictions = model.predict(
    test_data["text"].astype(str)
)

accuracy = accuracy_score(
    test_data["intent"],
    predictions
)

print("\nEvaluation Results")
print("=" * 45)

print(f"Test accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")

print(
    classification_report(
        test_data["intent"],
        predictions,
        zero_division=0
    )
)

# Save trained model
model_path = MODEL_DIR / "intent_classifier.pkl"

joblib.dump(model, model_path)

# Save evaluation results
baseline_path = DATA_DIR / "baseline_metrics.json"
latest_path = DATA_DIR / "latest_metrics.json"

results = {
    "accuracy": float(accuracy),
    "test_examples": len(test_data),
    "training_examples": len(train_data),
    "intents": sorted(train_data["intent"].unique().tolist())
}

# Preserve original baseline on subsequent training runs
if not baseline_path.exists():

    with open(baseline_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nInitial baseline saved.")

else:

    with open(latest_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nLatest evaluation saved separately.")

print("\nModel saved:", model_path)
print("Training completed successfully!")
