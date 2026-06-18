import numpy as np
from model_loader import load_tflite_model, predict_with_tflite

classes = [
    "Cardboard",
    "Glass",
    "Metal",
    "Paper",
    "Plastic",
    "Trash"
]

def preprocess(image):
    image = image.convert("RGB")
    image = image.resize((224,224))
    image = np.array(image)
    image = image.astype("float32") / 255.0
    image = np.expand_dims(
        image,
        axis=0
    )
    return image

def detect_illegal_dumping(image):
    interpreter = load_tflite_model()
    prediction = predict_with_tflite(interpreter, image)

    confidence = float(np.max(prediction))
    waste_type = classes[np.argmax(prediction)]

    if confidence < 0.70:
        risk = "High"
    elif confidence < 0.85:
        risk = "Medium"
    else:
        risk = "Low"

    return waste_type, confidence, risk