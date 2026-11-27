from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, World! Your Flask app is running."

@app.route("/api/status")
def status():
    return jsonify({"status": "online", "version": "1.0"})

if __name__ == "__main__":
    app.run(debug=True)
