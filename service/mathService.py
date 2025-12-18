import requests

"""
A simple math service that creates API end points for basic math operations.
All operations are defined in mathFunctions.py
"""
from flask import Flask, request, jsonify
from mathFunctions import isPrime

app = Flask(__name__)

@app.route('/prime/<int:n>', methods=['GET'])
def is_prime_route(n):
    response = requests.get(f'http://localhost:5000/isPrime/{n}')
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True)

