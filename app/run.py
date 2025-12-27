from flask import Flask, render_template, send_from_directory, jsonify, request
import os, json

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/specs")
def specs():
    return send_from_directory("static", "project_specifications.json")

@app.route("/api/sample_iot")
def sample_iot():
    return send_from_directory("static", "sample_iot_data.json")

@app.route("/api/sample_prediction")
def sample_prediction():
    return send_from_directory("static", "sample_prediction.json")

@app.route("/api/predict", methods=["POST"])
def predict():
    # Simulation: return sample_prediction.json or echo provided image filename
    data = request.json or {}
    try:
        with open(os.path.join(app.static_folder, "sample_prediction.json")) as f:
            sample = json.load(f)
    except Exception as e:
        sample = {"error": str(e)}
    # If client sends {"simulate":"random"} we can rotate predictions; keep static for now
    return jsonify(sample)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)