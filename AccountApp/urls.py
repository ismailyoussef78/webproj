from django.urls import path
from .models import *
from .views import *

urlpatterns = [
    path('home/', views.home, name='home'),
    path('specialities/', views.list_specialities, name='specialities'),
    path('specialities/<int:id>/', views.speciality_detail, name='speciality_detail'),
]