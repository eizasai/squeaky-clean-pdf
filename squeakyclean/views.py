from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from django.core.files.base import ContentFile
import pathlib
from django.utils.datastructures import MultiValueDictKeyError
from . import classification
import time
import random
import numpy as np

# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, "squeakyclean/home.html", {})
    def post(self, request):
        try:
            file = request.FILES["pdf"]
        except MultiValueDictKeyError:
            return render(request, "squeakyclean/home.html", {"message": ""})

        fout = open("squeakyclean/cached_files/" + file.name, 'wb+')
        file_content=ContentFile(file.read())
        for chunk in file_content.chunks():
            fout.write(chunk)
        fout.close()
        # index_result = classification.get_classification("squeakyclean\\cached_files\\" + file.name)
        result = classification.classify_api("squeakyclean\\cached_files\\" + file.name)
        message = ["Safe", "Dangerous"][np.argmax(result)]
        benign = np.round(result[0] * 100, 2)
        malicious = np.round(result[1] * 100, 2) 

        pathlib.Path.unlink("squeakyclean/cached_files/" + file.name)
        pathlib.Path.unlink("squeakyclean/cached_files/pdf_to_byte_plot.png")
        return render(request, "squeakyclean/home.html", {"message": message, "benign":benign, "malicious":malicious})
    
    
    
