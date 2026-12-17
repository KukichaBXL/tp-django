from django.db import models

class Tache(models.Model):
    titre = models.CharField(max_length=100)

    def __str__(self):
        return self.titre

class Depense(models.Model):
    nom = models.CharField(max_length=100)
    montant = models.FloatField()

class Notes(models.Model):
    contenu = models.TextField(blank=True)