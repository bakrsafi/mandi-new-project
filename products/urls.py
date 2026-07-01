from django.contrib import admin
from django.urls import path ,include
from .views import index
from . import views


urlpatterns = [
    path("api/", index),
    path('',views.home,name='home' ),
]
