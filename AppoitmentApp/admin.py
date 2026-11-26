from django.contrib import admin

from .models import Appointment


#admin.site.register(Appointment)
@admin.action(description="make them confirmed")
def confirmed_appointment(model,req,queryset):
    queryset.update(status="CONFIRMED")


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions=[confirmed_appointment]
    list_display = ('id', 'patient', 'doctor', 'appointment_date', 'reason', 'status', 'duration_minutes', 'created_at', 'updated_at')
    list_filter = ('status', 'appointment_date', 'doctor', 'patient')
    list_editable = ('status',)
    search_fields = ('patientusername', 'doctorusername', 'reason')
    ordering = ('-appointment_date',)
