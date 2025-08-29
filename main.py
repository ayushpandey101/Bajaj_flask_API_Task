from flask import Flask, request, jsonify
import re
import os

app = Flask(__name__)

USER_ID = "ayush_pandey_08102002"
EMAIL = "ayushpandey2022@vitbhopal.ac.in" 
ROLL_NUMBER = "22BCE10591"

def process_data(data):
    even_numbers = []
    odd_numbers = []
    alphabets = []
    special_characters = []
    total_sum = 0
    alpha_chars = []

    for item in data:
        if isinstance(item, str):
            if item.isdigit():
                num = int(item)
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
                total_sum += num
            elif re.match(r'^[a-zA-Z]+$', item):
                alphabets.append(item.upper())
                alpha_chars.extend(list(item))
            else:
                special_characters.append(item)
                # Extract alphabets from special characters
                alpha_chars.extend([c for c in item if c.isalpha()])
        else:
             # Handle non-string items: treat numbers as digits, others as special
            if isinstance(item, int):
                if item % 2 == 0:
                    even_numbers.append(str(item))
                else:
                    odd_numbers.append(str(item))
                total_sum += item
            else:
                special_characters.append(str(item))

    # Process alpha characters with alternating case
    reversed_alpha = alpha_chars[::-1]
    concat_str = ''.join(
        char.upper() if i % 2 == 0 else char.lower() 
        for i, char in enumerate(reversed_alpha)
    )

    return {
        "is_success": True,
        "user_id": USER_ID,
        "email": EMAIL,
        "roll_number": ROLL_NUMBER,
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(total_sum),
        "concat_string": concat_str
    }

@app.route('/bfhl', methods=['POST'])
def bfhl_post():
    try:
        data = request.get_json()
        if not data or 'data' not in data:
            raise ValueError("Invalid input: 'data' key missing")
        if not isinstance(data['data'], list):
            raise ValueError("Invalid input: 'data' must be a list")
        
        response = process_data(data['data'])
        return jsonify(response), 200
    except Exception as e:
        return jsonify({
            "is_success": False,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
            "error": str(e)
        }), 400

@app.route('/bfhl', methods=['GET'])
def bfhl_get():
    # Simple GET endpoint that returns user information
    return jsonify({
        "operation_code": 1,
        "user_id": USER_ID,
        "email": EMAIL,
        "roll_number": ROLL_NUMBER
    }), 200

@app.route('/', methods=['GET'])
def home():
    return "Server is running: Go to /bfhl", 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)