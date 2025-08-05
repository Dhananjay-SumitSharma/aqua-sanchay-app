import os
from flask import Flask, jsonify
from main1 import main as get_advice_function # Hamare purane logic ko import kiya

app = Flask(__name__)

@app.route('/', methods=['POST'])
def run_main_function():
    """
    Yeh function hamare main logic ko call karta hai aur result ko JSON format mein deta hai.
    """
    # Watsonx isko call karega. Humein koi parameter nahi chahiye.
    params = {} 
    result = get_advice_function(params)
    return jsonify(result)

# Cloud Foundry mein app ko chalu karne ke liye
port = os.getenv('PORT', 8080)
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=port)