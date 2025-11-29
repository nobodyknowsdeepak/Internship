#!/usr/bin/env python3
"""
Minimal Flask API project using only Python.
Run: python app.py
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return jsonify({"message": "Flask API is running"})

# Simple GET API (explicit methods added)
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"reply": "Hello from the API"})

# Echo POST API
@app.route('/hello')
def hello():
    return jsonify({"reply": "Hello from the API"})

# Echo POST API
@app.route('/echo', methods=['POST'])
def echo():
    data = request.get_json() or {}
    return jsonify({"you_sent": data})

# Add two numbers
@app.route('/add', methods=['POST'])
def add():
    data = request.get_json() or {}
    a = data.get('a')
    b = data.get('b')
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return jsonify({"error": "Send numbers 'a' and 'b'"}), 400
    return jsonify({"result": a + b})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
