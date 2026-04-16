from flask import Flask, render_template, request, jsonify
from model import model, extract_features, explain_url
from database import save_scan, get_history

app = Flask(__name__)

@app.route("/")
def home():
    history = get_history()
    return render_template("index.html", history=history)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    url = data["url"]

    # Extract features
    features = [extract_features(url)]

    # Prediction
    prediction = model.predict(features)[0]
    confidence = model.predict_proba(features)[0][prediction]

    result = "Malicious" if prediction == 1 else "Safe"

    # Explanation (NEW 🔥)
    reasons = explain_url(url)

    # Save history
    save_scan(url, result, confidence)

    return jsonify({
        "result": result,
        "confidence": round(confidence * 100, 2),
        "reasons": reasons
    })

if __name__ == "__main__":
    app.run(debug=True)
