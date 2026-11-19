from django.db import models
from django.contrib.auth.models import  
from django.core.validators import MinLenghtValidator , MaxLenghtValidator
from django.untils import timezone
from django.core.exceptions import ValidationError
class User(AbstractUser):
    pass 
class Doctor(User):
    license_number = models.charfield(max_length=6,unique=True,validators=[MinLenghtValidator(6),MaxLenghtValidator(6)])
    phone = models.charfield(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    Specialities = models.ManyToManyField(
        "Speciality",
        related_name='doctors'
    )
    number_validator = RegexValidator(
    message="National ID must be exactly 8 digits.",
    ragex=r'^\d{8,10}$')
def validate_birth_date(v):
    if v > timezone.localdate():
        raise ValidationError("Birth date cannot be in the future.")
class Patient(User):
    nationel_id = models.charfield(max_length=8,unique= True,validators=[number_validator])
    phone = models.charfield(max_length=8,validators=[number_validator])
    birth_date= models.Datefield(validators=[])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class Speciality(models.Model): 
    name = model.charfield(max_length= 255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    