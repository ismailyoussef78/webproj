from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Doctor, Patient, Speciality, User
from AppoitmentApp.models import Appointment


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Information', {
            'fields': ('email', 'first_name', 'last_name'),
        }),
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    inlines = [AppointmentStacked]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


admin.site.register(Speciality)