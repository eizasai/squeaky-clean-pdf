import numpy as np
import tensorflow.lite as tflite  # Use 'tflite_runtime.interpreter' if using tflite-runtime
import cv2
from PIL import Image
from . import pdf_to_byteplot
import requests
import os
from constants import key

def classify_api(pdf_path):
    image_path = pdf_to_byteplot.pdf_to_byteplot(pdf_path)
    file = open(image_path, "rb")
    files = {
        'image': file.read()
    }
    response = requests.post(
        "https://studio.edgeimpulse.com/v1/api/{projectId}/classify/image" % 659889,
        headers={'x-api-key': key, 'Content-Type': "multipart/form-data"},
        files=files
    )
    data = response.json()
    print(data)
    return data

def get_classification(pdf_path):
    '''
    Model
    '''
    image_path = pdf_to_byteplot.pdf_to_byteplot(pdf_path)
    get_hex_features(image_path)
    # Load TFLite model
    interpreter = tflite.Interpreter(model_path="tflite_learn_3_new.tflite")
    interpreter.allocate_tensors()

    # Get model input/output details
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    # Read raw hex features from a .txt file
    with open("squeakyclean\\cached_files\\raw_features.txt", "r") as file:
    # Read the line, split by commas, remove whitespace, and convert hex to int
        raw_features = np.array([int(x, 16) for x in file.readline().split(', ')], dtype=np.float32)
    file.close()
    # Ensure the input shape matches the model’s expected size
    input_shape = input_details[0]['shape']


    # if raw_features.shape[0] != np.prod(input_shape):
    #     raise ValueError(f"Input shape mismatch: Expected {np.prod(input_shape)}, got {raw_features.shape[0]}")

    # Reshape to match model input
    input_data = raw_features.reshape(input_shape)

    # Set input tensor
    interpreter.set_tensor(input_details[0]['index'], input_data)

    # Run inference
    interpreter.invoke()

    # Get model output
    output_data = interpreter.get_tensor(output_details[0]['index'])
    print("Model Output:", output_data)

    # If it's a classification model, get the predicted class
    predicted_class = np.argmax(output_data)
    print("Predicted Class:", predicted_class)
    return predicted_class
    
def get_hex_features(image_path):
    '''
    Convert to raw feature array
    '''
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    image_resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
    byte_array = image_resized.flatten().astype(np.uint8)
    hex_array = [f'0x{byte:02X}' for byte in byte_array]
    with open('squeakyclean\\cached_files\\raw_features.txt', 'w') as file:
        file.write(', '.join(hex_array))
    file.close()

    # img = Image.open(image_path)
    # img = img.convert("L")  # Ensure the image is in RGBA format
    # pixels = list(img.getdata())
    # image_resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
    # # print(pixels)
    # # print(np.array(pixels).shape)
    # hex_array = []
    # hex_color = ', '.join([f'0x{pixel:02X}' for pixel in pixels])
    # hex_array.append(hex_color)
    # # print(hex_array)
    # with open("squeakyclean\\cached_files\\raw_features.txt", 'w') as file:
    #     file.write(", ".join(hex_array))
    # file.close()
    # return hex_array
