import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load model
model = load_model("id_card_model.h5")

class_names = [
    "aadhar_back",
    "aadhar_front",
    "pan",
    "unknown"
]

# Test image
img_path = "test.jpeg"

# Load image
img = image.load_img(
    img_path,
    target_size=(224, 224)
)

img_array = image.img_to_array(img)

img_array = img_array / 255.0

img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)

predicted_class = class_names[np.argmax(prediction)]

confidence = np.max(prediction) * 100

print("Prediction:", predicted_class)
print("Confidence:", round(confidence, 2), "%")