from django.contrib import admin

# Register your models here.
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("id", "nom", "prenom", "age", "statut", "email")
    list_filter = ("statut",)
    
