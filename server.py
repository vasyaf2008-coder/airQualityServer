from flask import Flask, request
from flask import jsonify

app = Flask(__name__)

@app.route('/api/data', methods=['POST'])
def receive_data():
    data = request.json
    print("Получено:", data)
    return jsonify({"status": "ok"})

@app.route('/')
def home():
    return "Server is running"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)