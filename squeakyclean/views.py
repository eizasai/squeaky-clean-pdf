from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from django.core.files.base import ContentFile

# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, "squeakyclean/home.html", {})
    def post(self, request):
        message = "Posted"
        file = request.FILES["pdf"]
        fout = open(file.name, 'wb+')
        file_content=ContentFile(file.read())

        for chunk in file_content.chunks():
            fout.write(chunk)
        fout.close()
        return render(request, "squeakyclean/home.html", {"message": message})