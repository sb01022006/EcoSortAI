import streamlit as st
import numpy as np

@st.cache_resource
def load_tflite_model():
    try:
        import tflite_runtime.interpreter as tflite
    except ImportError:
        import tensorflow.lite as tflite

    interpreter = tflite.Interpreter(model_path="model/waste_classifier.tflite")
    interpreter.allocate_tensors()
    return interpreter

def predict_with_tflite(interpreter, image):
    # Preprocess image
    image = image.convert("RGB")
    image = image.resize((224, 224))
    image = np.array(image)
    image = image.astype("float32") / 255.0
    processed = np.expand_dims(image, axis=0)

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    interpreter.set_tensor(input_details[0]['index'], processed)
    interpreter.invoke()
    prediction = interpreter.get_tensor(output_details[0]['index'])[0]

    return prediction
