from django.urls import path

from . import views

app_name = "second"

urlpatterns = [
    path("", view=views.home_view, name="home"), # main:home
]