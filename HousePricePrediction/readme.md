# Bangalore House Price Prediction Web Application

This project is a machine learning web application that predicts house prices in Bangalore based on user inputs such as location, total square feet, number of bedrooms, and number of bathrooms.

The application demonstrates how a trained machine learning model can be deployed through a Flask API and integrated with a web interface for real-time predictions. It showcases practical skills in machine learning, backend development, and full-stack integration.

---

## Project Overview

The system allows users to enter property details and instantly receive an estimated house price. The prediction is generated using a trained regression model and served through a REST API built with Flask.

This project represents a complete end-to-end machine learning workflow:

Data preprocessing
Feature engineering
Model training
Model serialization
API development
Frontend integration

---

## Key Features

* Real-time house price prediction based on user inputs
* REST API built using Flask
* Simple and interactive web interface
* Dynamic loading of location data from the trained model
* Modular and production-style project structure
* End-to-end machine learning deployment workflow

---

## Machine Learning Model

The prediction model is based on **Linear Regression** and was trained using housing data from Bangalore. The model includes feature engineering and categorical encoding techniques to improve prediction accuracy.

### Input Features

* Total square feet
* Number of bedrooms
* Number of bathrooms
* Location

### Output

* Estimated house price (in Lakhs)

---

## Tech Stack

### Backend

* Python
* Flask
* NumPy
* Scikit-learn

### Frontend

* HTML
* CSS
* JavaScript

### Machine Learning

* Linear Regression
* Feature Engineering
* Model Serialization using Pickle

---

## Project Structure

```
HousePricePrediction

client/
    app.html
    app.css
    app.js

server/
    server.py
    util.py

artifacts/
    banglore_home_prices_model.pickle
    columns.json

model/
    banglore_home_prices_final.ipynb

requirements.txt
README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/anirudh-agent/Projects.git
```

Navigate to the project directory:

```
cd HousePricePrediction
```

Create a virtual environment (optional but recommended):

```
python -m venv venv
```

Activate the virtual environment:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask server:

```
python server.py
```

Open the web interface:

```
client/app.html
```

You can now enter property details and receive real-time price predictions.

---

## API Endpoints

### Get Available Locations

```
GET /get_location_names
```

Returns the list of supported locations.

### Predict House Price

```
POST /predict_home_price
```

Request parameters:

* total_sqft
* bhk
* bath
* location

Response:

```
{
  "estimated_price": value
}
```

---

## Future Improvements

* Deploy the application to a cloud platform (Render / AWS / Azure)
* Improve user interface and responsiveness
* Add input validation and error handling
* Support additional datasets and cities
* Convert the model into a production-ready API service

---

## Learning Outcomes

This project demonstrates:

* Machine learning model development and deployment
* REST API design using Flask
* Frontend and backend integration
* Real-world software project structuring
* End-to-end ML system implementation

---

## Author

Sam Anirudh Malarvannan

GitHub
https://github.com/anirudh-agent

LinkedIn
https://www.linkedin.com/in/samanirudhmalarvannan

Email
[sam.anirudh.dev@gmail.com](mailto:sam.anirudh.dev@gmail.com)
