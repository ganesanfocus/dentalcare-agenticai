from flask import Flask, jsonify, request
from app.graph import graph

app = Flask(__name__)

@app.route("/start_workflow", methods=["POST"])
def start_workflow():
    data = request.json
    # Run graph here...
    return jsonify({"status": "Workflow started", "patient_id": data.get("patient_id")})

if __name__ == "__main__":
    app.run(debug=True, port=5000)