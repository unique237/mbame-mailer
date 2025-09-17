from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return "Mailer service is awake 🚀"

@app.route("/ping")
def ping():
    return jsonify(status="ok")

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json(force=True)          # force=True → no Content-Type needed while testing
    print("Incoming payload:", data)             # we’ll remove this later
    return jsonify(ok=True, echo=data)           # echo back what we got