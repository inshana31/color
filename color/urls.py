from django.urls import path
from visitor import views

urlpatterns = [
    path('', views.user_form, name='user_form'),
    path('result/', views.result, name='result'),
]