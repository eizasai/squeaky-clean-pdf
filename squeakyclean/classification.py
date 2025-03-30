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
    project_id = '659889'
    url = f"https://studio.edgeimpulse.com/v1/api/{project_id}/classify/image"
    headers = {
        'x-api-key': key  
    }
    with open(image_path, 'rb') as image_file:
        files = {'image': (image_path, image_file, 'image/png')}       
        response = requests.post(url, headers=headers, files=files)

    print(response.json())  # This assumes the response is JSON
    data = response.json()
    results = [data["result"]["benign"], data["result"]["malicious"]]
    return results