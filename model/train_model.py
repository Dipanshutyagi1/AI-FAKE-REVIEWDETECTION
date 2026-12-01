import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "app"))

from preprocessing import clean_text

# Load dataset
df = pd.read_csv("data/fake reviews dataset.csv")

# Use cleaned reviews and labels
X = df["text_"].fillna("").apply(clean_text)
y = df["label"]

# Convert text into numbers using TF-IDF
vectorizer = TfidfVectorizer(max_features=5000)

X_tfidf = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_tfidf, y, test_size=0.2, random_state=42
)

print("Training reviews:", X_train.shape[0])
print("Testing reviews:", X_test.shape[0])

print("Original reviews:", len(X))
print("TF-IDF shape:", X_tfidf.shape)
# Create Machine Learning model
model = LogisticRegression(max_iter=1000)

# Train the model
model.fit(X_train, y_train)

print("Model training completed!")
from sklearn.metrics import accuracy_score

# Make predictions on testing data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
print("Model Accuracy Percentage:", round(accuracy * 100, 2), "%")
# Save the trained model and TF-IDF vectorizer
joblib.dump(model, "model/fake_review_model.pkl")
joblib.dump(vectorizer, "model/tfidf_vectorizer.pkl")

print("Model saved successfully!")