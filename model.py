import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("malicious_phish.csv")

# Convert labels
df['label'] = df['type'].apply(lambda x: 0 if x == 'benign' else 1)

# Feature extraction
def extract_features(url):
    return [
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('@'),
        url.count('?'),
        url.count('='),
        url.count('http'),
        url.count('https'),
        sum(c.isdigit() for c in url)
    ]

# Explanation function (NEW 🔥)
def explain_url(url):
    reasons = []
    if len(url) > 30:
        reasons.append("URL is too long")
    if "login" in url or "verify" in url:
        reasons.append("Contains suspicious keywords")
    if "@" in url:
        reasons.append("Contains '@' symbol")
    if url.count('-') > 2:
        reasons.append("Too many hyphens")
    return reasons

# Prepare dataset
X = df['url'].apply(extract_features).tolist()
y = df['label']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
print("✅ Model trained!")
print("📊 Accuracy:", accuracy_score(y_test, y_pred))
