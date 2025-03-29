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