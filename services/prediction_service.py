import tensorflow as tf
import numpy as np
from utils.image_helper import prepare_image

model = tf.keras.models.load_model(
    "model/id_card_model.h5",
    compile=False
)

classes = ["aadhar_back", "aadhar_front", "pan", "unknown"]

def predict_image(file):

    img = prepare_image(file)

    pred = model.predict(img)

    return {
        "class": classes[np.argmax(pred)],
        "confidence": float(np.max(pred))
    }