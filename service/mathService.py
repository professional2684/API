from fastapi import APIRouter
import requests
from utilities.mathFunctions import isPrime

"""
A simple math service that creates API end points for basic math operations.
All operations are defined in mathFunctions.py
"""
from flask import Flask, request, jsonify

math_router = APIRouter()
app = math_router

@app.route('/math/prime', methods=['GET'])
def is_prime_route():
    # Expect `n` as a query parameter, e.g. /math/prime?n=7
    n = request.args.get('n')
    if n is None:
        return jsonify({'error': 'missing query parameter "n"'}), 400
    try:
        n_val = int(n)
    except ValueError:
        return jsonify({'error': 'query parameter "n" must be an integer'}), 400

    response = isPrime(n_val)
    return jsonify({'number': n_val, 'is_prime': response})


