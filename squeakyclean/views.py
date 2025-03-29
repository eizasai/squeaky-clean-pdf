from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from django.core.files.base import ContentFile
import pathlib
from django.utils.datastructures import MultiValueDictKeyError
from . import pdf_to_byteplot
import time
import random

# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, "squeakyclean/home.html", {})
    def post(self, request):
        index_result = random.randint(0, 1)
        message = ["Safe", "Dangerous"][index_result]
        try:
            file = request.FILES["pdf"]
        except MultiValueDictKeyError:
            return render(request, "squeakyclean/home.html", {"message": ""})

        fout = open("squeakyclean/cached_files/" + file.name, 'wb+')
        file_content=ContentFile(file.read())
        for chunk in file_content.chunks():
            fout.write(chunk)
        fout.close()
        pdf_to_byteplot("squeakyclean/cached_files/" + file.name)
        pathlib.Path.unlink("squeakyclean/cached_files/" + file.name)
        return render(request, "squeakyclean/home.html", {"message": message})
    
    
    
'''
Model
'''
import numpy as np
import tensorflow.lite as tflite  # Use 'tflite_runtime.interpreter' if using tflite-runtime

# Load TFLite model
interpreter = tflite.Interpreter(model_path="tflite_learn_3_new.tflite")
interpreter.allocate_tensors()

# Get model input/output details
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Read raw hex features from a .txt file
with open("raw_feature_text_benign.txt", "r") as file:
    # Read the line, split by commas, remove whitespace, and convert hex to int
    raw_features = np.array([int(x, 16) for x in file.readline().split(', ')], dtype=np.float32)

# Ensure the input shape matches the model’s expected size
input_shape = input_details[0]['shape']
if raw_features.shape[0] != np.prod(input_shape):
    raise ValueError(f"Input shape mismatch: Expected {np.prod(input_shape)}, got {raw_features.shape[0]}")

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
    
    
'''
Convert to raw feature array
'''

import numpy as np
import cv2

# Load the PNG image in grayscale mode
image_path = "input.png"  # Replace with your actual image path
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Resize to 256x256 to match Edge Impulse model input
image_resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)

# Flatten image into a 1D array and convert pixels to hex
hex_features = [f"0x{pixel:02X}" for pixel in image_resized.flatten()]

# Save hex features to a text file
with open("hex_features.txt", "w") as file:
    file.write(", ".join(hex_features))

print("Converted PNG to 65536 hex features and saved to hex_features.txt.")