"""Train and evaluate the network-traffic classifier."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
data = pd.read_csv(ROOT / "data" / "network_traffic_sample.csv")
X = data.drop(columns=["attack_type"])
y = data["attack_type"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
model = RandomForestClassifier(n_estimators=250, random_state=42, class_weight="balanced")
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, pred):.3f}")
print(classification_report(y_test, pred))
joblib.dump({"model": model, "features": list(X.columns)}, ROOT / "models" / "attack_classifier.joblib")
ConfusionMatrixDisplay.from_predictions(y_test, pred, xticks_rotation=35)
plt.tight_layout()
plt.savefig(ROOT / "confusion_matrix.png", dpi=160)
print("Saved model and confusion_matrix.png")
