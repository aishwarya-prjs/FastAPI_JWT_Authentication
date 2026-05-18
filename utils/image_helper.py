import numpy as np
from PIL import Image
import io
from tensorflow.keras.preprocessing import image

def prepare_image(file):

    img = Image.open(io.BytesIO(file.file.read()))
    img = img.resize((224, 224))

    img_array = image.img_to_array(img)
    img_array = img_array / 255.0

    return np.expand_dims(img_array, axis=0)