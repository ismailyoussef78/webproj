from django.urls import path
from .views import *
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns = [
    path('home/', home, name='homePage'),
    path('specialities/', ListeSpecialitiesView.as_view(), name='listSpecialities'),
    path('specialities/<int:id>/', detail_speciality, name='detailSpeciality'),
    path('specialities/create/', AddSpecialityView.as_view(), name='CreateSpeciality'),
    path('patients/', ListePatientsView.as_view(), name='listPatients'),
    path('patients/<int:pk>/update/', UpdatePatientView.as_view(), name='update_patient'),
    path('patients/<int:id>/appointments/', MesRendezvous.as_view(), name='listRendezVousByPatient'),
    path('appointments/<int:pk>/update/', UpdateRdvView.as_view(), name='update_rdv'),
    path('appointments/<int:pk>/delete/', DeleteAppointment.as_view(), name='delete_rdv'),
    path('login/',LoginView.as_view(
        template_name='accounts/login_form.html'
    ),name='login'),

    
]