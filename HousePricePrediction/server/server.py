from flask import Flask, request, jsonify
from flask_cors import CORS
import util
import logging

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)
CORS(app) # Enables CORS for all routes

@app.route('/')
def home():
    return jsonify({"message": "Server is running successfully!"}), 200

@app.route('/get_location_names', methods=['GET'])
def get_location_names():
    try:
        locations = util.get_location_names()
        return jsonify({'locations': locations}), 200
    except Exception as e:
        logging.error(f"Error fetching locations: {e}")
        return jsonify({'error': 'Failed to load locations', 'details': str(e)}), 500

@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    try:
        # Support both form data and JSON payloads
        data = request.form if request.form else request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        # Validate required fields
        required_fields = ['total_sqft', 'location', 'bhk', 'bath']
        for field in required_fields:
            if field not in data or str(data[field]).strip() == "":
                return jsonify({'error': f'Missing or empty field: {field}'}), 400

        # Parse inputs
        total_sqft = float(data['total_sqft'])
        location = data['location']
        bhk = int(data['bhk'])
        bath = int(data['bath'])

        # Validate values
        if total_sqft <= 0 or bhk <= 0 or bath <= 0:
            return jsonify({'error': 'Area, BHK, and Bathrooms must be greater than zero'}), 400

        # Predict
        estimated_price = util.get_estimated_price(location, total_sqft, bhk, bath)
        
        logging.info(f"Predicted price for {total_sqft} sqft, {bhk} BHK, {bath} Bath in {location}: {estimated_price} Lakhs")
        return jsonify({'estimated_price': estimated_price}), 200

    except ValueError:
        return jsonify({'error': 'Invalid data type. Ensure numbers are passed for sqft, bhk, and bath.'}), 400
    except Exception as e:
        logging.error(f"Error predicting price: {e}")
        return jsonify({'error': 'Server error during prediction', 'details': str(e)}), 500

if __name__ == "__main__":
    logging.info("Starting Flask Server For Home Price Prediction...")
    util.load_saved_artifacts()
    app.run(host='0.0.0.0', port=5000, debug=True)