import os
from flask import Flask, jsonify
# Hum main1.py se apne logic waale function ko import kar rahe hain
from main1 import main as get_advice_function 

app = Flask(__name__)

@app.route('/', methods=['POST'])
def run_main_function():
    params = {} 
    result = get_advice_function(params)
    return jsonify(result)

# Render.com mein app ko chalu karne ke liye
port = os.getenv('PORT', 8080)
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=port)