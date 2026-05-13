from django.urls import path
from . import views

urlspatterns =[
    path("principal/", views.home ,name="home" )
]