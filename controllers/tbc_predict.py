from tensorflow.keras.models import load_model
from datetime import datetime
import numpy as np
import cv2
from auth.token import decodeJWT
from helper.response import ApiResponse
import shutil
import random
import string
import os
from decouple import config
import posixpath
from model.tbc_predict_model import UserImageTBC

# Load the trained model

# Load the trained model
model = load_model('models/tbc/v1/tbc_model.h5')

def classify_image_tbc(session, token, file):
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token. ")
    
    user_id = decoded_token.get("user_id")
    # Read and preprocess the image
    contents = file.file.read()  # Use file.file.read() to get the file contents
    img = cv2.imdecode(np.frombuffer(contents, np.uint8), cv2.IMREAD_GRAYSCALE)  # Use np.frombuffer instead of np.fromstring
    img = cv2.resize(img, (150, 150))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    # Perform tuberculosis classification using the loaded model
    predictions = model.predict(img)
    class_labels = ['Normal', 'Tuberculosis']
    predicted_class = class_labels[np.argmax(predictions[0])]

    upload_image(session, user_id, file, predicted_class)
    # Return the predicted tuberculosis class
    return ApiResponse(status_code=200, message="Photo have been uploade. ", data=predicted_class)

def upload_image(session, user_id, file, predicted_class):
    photo_name = create_random_name(20)
    file_path = os.path.join("uploads", "user_dataset", predicted_class, photo_name + ".png")
    current_time = datetime.now()

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    base_url = config("base_url")  # Replace with your actual base URL
    photo_url = base_url + posixpath.join("uploads", "user_dataset", predicted_class, photo_name + ".png")

    new_photo = UserImageTBC(
        image_class = predicted_class,
        image = photo_url,
        created_by = user_id,
        created_at = current_time
    )
    session.add(new_photo)
    session.commit()

def create_random_name(length):
    letters = string.ascii_letters
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string