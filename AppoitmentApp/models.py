from django.db import models
from accountApp.models import Doctor , patient 

# Create your models here.

class Appointment(models.Model):
    reason = models.TextField()
    presctription = models.FileField(
        bank=True,
        upload_to='prescription/',
    )
    class Status(model):
        PENDING  = "PENDING"
        CONFIRMED = "CONFIRMED","confirme"
        CANCELLED =  "CANCELLED","annule"
    status = models.CharField(max_length=10,choices=Status,default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    Appointment_date= models.DateTimeField()
    Doctor = models.Foreignkey('Account.Doctor',on_delete=models.CASCADE,related_name='appointments')
    Patient = models.Foreignkey('AccountApp.Patient' ,on_delete=models.CASCADE,related_name='appointments')

        