from django.urls import path
from . import views
app_name = "squeakyclean"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home")
]