from flask import Flask, request, jsonify
from flask_cors import CORS
import json, os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # allow requests from your HTML app

REPORTS_FILE = "reports.json"

# Helper: Load existing reports
def load_reports():
    if not os.path.exists(REPORTS_FILE):
        return []
    with open(REPORTS_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []

# Helper: Save reports
def save_reports(data):
    with open(REPORTS_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "PulseBridge API is running"}), 200

@app.route("/api/reports", methods=["POST"])
def receive_report():
    try:
        report = request.get_json()
        if not report:
            return jsonify({"error": "Invalid JSON"}), 400

        reports = load_reports()
        report["receivedAt"] = datetime.utcnow().isoformat()
        reports.append(report)
        save_reports(reports)

        return jsonify({"status": "ok", "message": "Report received"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/reports", methods=["GET"])
def get_reports():
    reports = load_reports()
    return jsonify(reports), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
