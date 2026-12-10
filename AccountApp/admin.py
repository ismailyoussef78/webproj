from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'updated_at')
    search_fields = ('name','id')
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Description', {
            'fields': ('name',)
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name', 'email',
        'license_number', 'Phone', 'is_active', 'created_at'
    )
    list_filter = ('specialities', 'is_active', 'created_at')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'license_number', 'Phone')
    ordering = ('last_name', 'first_name')
    readonly_fields = ('created_at', 'updated_at', 'last_login', 'date_joined')
    filter_horizontal = ('specialities', 'groups', 'user_permissions')

    fieldsets =  (
        ('Professional information', {
            'fields': ('license_number', 'Phone', 'specialities')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name', 'email',
        'national_id', 'Phone', 'birth_date', 'is_active',
        'created_at', 'updated_at'
    )
    list_filter = ('is_active', 'birth_date', 'created_at')
    list_editable = ('is_active',)
    search_fields = (
        'username', 'first_name', 'last_name',
        'email', 'national_id', 'Phone'
    )
    ordering = ('last_name', 'first_name')
    readonly_fields = ('last_login', 'date_joined', 'created_at', 'updated_at')

    fieldsets = (
        ('Account', {
            'fields': ('username', 'password', 'is_active')
        }),
        ('Personal information', {
            'fields': ('first_name', 'last_name', 'email', 'Phone', 'birth_date')
        }),
        ('Identification', {
            'fields': ('national_id',)
        }),
        ('Planification', {
            'fields': ('last_login', 'date_joined', 'created_at', 'updated_at')
        }),
    )

 
@admin.register(User)
class userAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        'information', {
            'fields': ('Email', 'first_name', 'last_name')
        }),





class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
class DoctorPersClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)

class PatientPersClass(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)

