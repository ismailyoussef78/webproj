from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model=Appointment
        fields=['appointment_date','reason']
        labels=(
            'appointment_date':'Date de RDV'
            'reason':'Raison/Motif'
        )
        widgets = {
            'appointement_date':forms.DateTimeInput(
                attrs={'type':'datetime=local'},
                format="%Y-%m-%dT%H:%M"
            ),
            'reason':forms.Textarea(attrs={'rows':})
        }