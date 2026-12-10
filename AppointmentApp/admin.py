from django.contrib import admin
from .models import Appointment
from django.utils import timezone 
from datetime import timedelta


@admin.action(description='Confirm selected appointments')
def confirm_appointment(model,req,queryset):
    queryset.update(status='Confirmed')

class AppointmentFilter(admin.SimpleListFilter):
    title='Date de rdv'
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return(
            ('today','Today'),
            ('upcoming','Upcoming app'),
            ('week','This week'),
        )
    def queryset(self, request, queryset):
        today=timezone.now()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcoming':
            return queryset.filter(appointment_date__gt=today)
        if self.value()=='week':
            start= today - timedelta(days=today.weekday())
            end=start + timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))
        return queryset
         
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = (
        'id', 'patient', 'doctor', 'appointment_date',
        'reason', 'status', 'duration_minutes',
        'created_at', 'updated_at'
    )

    list_filter = [AppointmentFilter]
    list_editable = ('status',)
    search_fields = ('patient__username', 'doctor__username', 'reason')
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status')
        }),
        ('Date and time', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Doctor / Patient', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    