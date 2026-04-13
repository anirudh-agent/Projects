import pickle
import json
import numpy as np
import logging

__locations = None
__data_columns = None
__model = None

def get_estimated_price(location, sqft, bhk, bath):
    try:
        loc_index = __data_columns.index(location.lower())
    except ValueError:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk
    if loc_index >= 0:
        x[loc_index] = 1

    return round(__model.predict([x])[0], 2)

def load_saved_artifacts():
    logging.info("Loading saved artifacts... start")
    global __data_columns
    global __locations
    global __model

    try:
        with open("./artifacts/columns.json", "r") as f:
            __data_columns = json.load(f)['data_columns']
            __locations = __data_columns[3:]  # first 3 columns are sqft, bath, bhk

        if __model is None:
            with open('./artifacts/banglore_home_prices_model.pickle', 'rb') as f:
                __model = pickle.load(f)
        logging.info("Loading saved artifacts... done")
    except Exception as e:
        logging.error(f"Failed to load artifacts: {e}")
        raise e

def get_location_names():
    return __locations

def get_data_columns():
    return __data_columns