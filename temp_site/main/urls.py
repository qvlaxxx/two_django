from django.urls import path

from . import views

app_name = "main"

urlpatterns = [
    path("", view=views.home_view, name="home"), # main:home
    path('experience/', views.check_experience, name='experience'), # main:experience
    path('popular/', views.popular_posts, name='popular'),
    path('student/', views.student, name='student'),
    path('wheater/', views.wheater, name='wheater'),
    path('about_view/', views.about_view, name='about_view'),
    path('contact/', views.contact, name='contact'),
]