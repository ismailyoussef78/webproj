from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import *


def home(request):
    return HttpResponse("Hello 3A27! Welcome to the home page.")


def list_specialities(request):
    specialities = Speciality.objects.all()
    return render(request, 'accounts/liste.html', {'specialities': specialities})


def speciality_detail(request, id):
    speciality = get_object_or_404(Speciality, id=id)
    doctors = speciality.doctors.all()
    return render(request, 'accounts/detailSpeciality.html', {
        'spec': speciality,
        'doctors': doctors,
    })