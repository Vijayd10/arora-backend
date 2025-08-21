from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Backend is running on IBM Code Engine!"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    return jsonify({"received_data": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
