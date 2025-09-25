from flask import Flask, request, jsonify, render_template
import joblib
import os

app = Flask(__name__)

# Path to trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "phish_detector.joblib")

# Load model
model = joblib.load(MODEL_PATH)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(force=True)
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "no url provided"}), 400

    # Predict
    pred = int(model.predict([url])[0])
    prob = float(model.predict_proba([url])[0, 1])

    return jsonify({
        "url": url,
        "is_phishing": bool(pred),
        "phishing_probability": prob
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
