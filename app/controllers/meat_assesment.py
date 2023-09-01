import tensorflow as tf
from tensorflow.keras.models import load_model
import matplotlib.pyplot as plt
from datetime import datetime
import numpy as np
import cv2
from core.auth.token import decodeJWT
from core.helper.response import ApiResponse
import shutil
import random
import string
import os
from decouple import config
import posixpath
from app.model.meat_assesment_model import MeatAssesmentImage

# Load the trained model
model = load_model('models/meat_assesment/v2/meat_assesment_model.h5')


def classify_image_meat_assesment(session, token, file):
    # Verify token
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token. ")

    user_id = decoded_token.get("user_id")

    # Prediction function
    img_bytes = file.file.read()  # Read the image file
    img = tf.image.decode_jpeg(img_bytes, channels=3)  # Decode JPEG image

    # Resize the image to match the expected input shape of your model
    img = tf.image.resize(img, (150, 150))  # Resize to (150, 150)

    # Convert pixel values to [0, 1]
    img = tf.image.convert_image_dtype(img, tf.float32)
    img = tf.expand_dims(img, axis=0)  # Add batch dimension

    # Defining class
    classes = None
    # Make predictions using the loaded model
    prediction = model.predict(img)

    # Assuming your model produces a single prediction value
    prediction_value_spoiled = prediction[0][0]
    prediction_value_fresh = prediction[0][1]

    prediction_percent_spoiled = prediction_value_spoiled * 100
    prediction_percent_fresh = prediction_value_fresh * 100

    # Format the probabilities as readable floating-point numbers
    formatted_percent_spoiled = "{:.0f}".format(prediction_percent_spoiled)
    formatted_percent_fresh = "{:.0f}".format(prediction_percent_fresh)

    # Define a threshold for considering predictions as "unknown"
    threshold_unknown = 10.0  # Adjust this threshold as needed

    if abs(prediction_percent_spoiled - prediction_percent_fresh) < threshold_unknown:
        classes = "Unknown"
    elif formatted_percent_spoiled > formatted_percent_fresh:
        classes = "Spoiled"
    else:
        classes = "Fresh"

    # Save image based on predicted classes
    upload_image(session, user_id, file, classes)

    # Set data response
    predicted_data = {
        'fresh_percentage': formatted_percent_fresh + "%",
        'spoiled_percentage': formatted_percent_spoiled + "%",
        'predicted_classes': classes
    }

    # Return the predicted tuberculosis class
    return ApiResponse(status_code=200, message="Prediction Success. ", data=predicted_data)


def upload_image(session, user_id, file, predicted_class):
    photo_name = create_random_name(20)
    file_path = os.path.join(
        "uploads", "meat_assesment", predicted_class, photo_name + ".png")
    current_time = datetime.now()

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    base_url = config("base_url")  # Replace with your actual base URL
    photo_url = base_url + \
        posixpath.join("uploads", "meat_assesment",
                       predicted_class, photo_name + ".png")

    new_photo = MeatAssesmentImage(
        image_class=predicted_class,
        image=photo_url,
        created_by=user_id,
        created_at=current_time
    )
    session.add(new_photo)
    session.commit()


def create_random_name(length):
    letters = string.ascii_letters
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string
