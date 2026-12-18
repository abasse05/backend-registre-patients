from django.db import models
from django.core.validators import MaxValueValidator

# Create your models here.
class Patient(models.Model):
    class Statut(models.TextChoices):
        ACTIF = "actif", "Actif"
        HOSPITALISE = "hospitalise", "Hospitalisé"
        SORTI = "sorti", "Sorti"
        TRANSFERE = "transfere", "Transféré"
        
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=150)
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(130)])
    statut = models.CharField(max_length=20, choices=Statut.choices, default=Statut.ACTIF)
    email = models.EmailField(blank=True)
    
    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.nom} {self.prenom}"