from flask import Flask, send_from_directory, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/run-python", methods=["POST"])
def run_python():
    result = subprocess.run(
        ["python", "agri_drone_agent.py"],
        capture_output=True,
        text=True
    )

    return jsonify({
        "output": result.stdout,
        "error": result.stderr
    })

if __name__ == "__main__":
    app.run(debug=False)